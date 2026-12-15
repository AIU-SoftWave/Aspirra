# PM3-05 — Prometheus & Grafana Monitoring and Alerting

**Issue:** `#90`  
**Branch:** `feature/90-pm3-05-prometheus-grafana`  
**Cluster Runtime:** Minikube `v1.39.0` (`docker` driver, Kubernetes `v1.37.0`)  
**Namespaces:** `monitoring` (observability stack) observing `aspirra` (8 microservices + `aspirra-db`)

---

## 1. Architecture Overview

The monitoring stack runs in the `monitoring` namespace using self-contained Kubernetes YAML manifests under `k8s/monitoring/` (no Helm chart dependency):

- **Prometheus (`prom/prometheus:v2.55.1`):**
  - Uses RBAC (`ServiceAccount/prometheus`, `ClusterRole/prometheus`, `ClusterRoleBinding/prometheus`) to discover Kubernetes nodes and endpoints.
  - Scrapes 6 job pools (`13` active targets total):
    1. `prometheus` (`localhost:9090/metrics`)
    2. `blackbox-exporter` (`blackbox-exporter.monitoring.svc.cluster.local:9115/metrics`)
    3. `aspirra-services-health` (8 targets via Blackbox HTTP `http_2xx` probe against `http://<service>.aspirra.svc.cluster.local:8080/health`, relabeling `service="<name>"`)
    4. `kubernetes-apiservers` (`https://192.168.49.2:8443/metrics`)
    5. `kubernetes-cadvisor` (`https://kubernetes.default.svc:443/api/v1/nodes/minikube/proxy/metrics/cadvisor`) — container CPU and memory metrics for all pods in `aspirra`
    6. `kubernetes-nodes` (`https://kubernetes.default.svc:443/api/v1/nodes/minikube/proxy/metrics`)
- **Blackbox Exporter (`prom/blackbox-exporter:v0.25.0`):**
  - Because the 8 Aspirra .NET services expose JSON `GET /health` (`{"status":"healthy"}`) rather than `/metrics`, Blackbox Exporter probes each service's `/health` endpoint over HTTP and exports `probe_success`, `probe_http_status_code`, and `probe_duration_seconds`.
- **Grafana (`grafana/grafana:11.3.1`):**
  - Auto-provisioned Prometheus datasource (`uid: prometheus`, pointing to `http://prometheus.monitoring.svc.cluster.local:9090`) and home dashboard `Aspirra Cluster & Services Overview` (`uid: aspirra-overview`) via `ConfigMap`s.
  - Configured for local demo viewing with anonymous read-only Viewer access (`GF_AUTH_ANONYMOUS_ENABLED=true`, `GF_AUTH_ANONYMOUS_ORG_ROLE=Viewer`) and no committed passwords or real secrets.

---

## 2. Manifest Inventory

| File | Kind(s) | Purpose |
|---|---|---|
| `k8s/monitoring/namespace.yaml` | `Namespace` | Creates `monitoring` namespace |
| `k8s/monitoring/blackbox-exporter.yaml` | `ConfigMap`, `Deployment`, `Service` | Configures `http_2xx` module and runs Blackbox Exporter on port `9115` |
| `k8s/monitoring/prometheus-config.yaml` | `ConfigMap` (`prometheus-config`) | Contains `prometheus.yml` scrape config and `alerts.yml` alerting rules |
| `k8s/monitoring/prometheus-deployment.yaml` | `ServiceAccount`, `ClusterRole`, `ClusterRoleBinding`, `Deployment`, `Service` | RBAC permissions + Prometheus server on port `9090` (`NodePort 30090`) |
| `k8s/monitoring/grafana.yaml` | 3 `ConfigMap`s, `Deployment`, `Service` | Provisioned datasource, dashboard provider, `aspirra-overview-dashboard.json` (9 panels), and Grafana on port `3000` (`NodePort 30300`) |

---

## 3. Alert Rules (`alerts.yml`)

```yaml
groups:
  - name: aspirra-service-alerts
    rules:
      - alert: AspirraServiceDown
        expr: probe_success{job="aspirra-services-health"} == 0
        for: 30s
        labels:
          severity: critical
          team: aspirra
        annotations:
          summary: "Aspirra service {{ $labels.service }} is down"
          description: "HTTP /health probe to {{ $labels.instance }} failed (probe_success == 0) for more than 30s."

      - alert: AspirraScrapeTargetDown
        expr: up == 0
        for: 1m
        labels:
          severity: warning
          team: aspirra
        annotations:
          summary: "Prometheus target {{ $labels.job }} ({{ $labels.instance }}) is down"
          description: "Prometheus could not scrape {{ $labels.instance }} in job {{ $labels.job }} for more than 1m."
```

---

## 4. Deployment & Verification Commands

```bash
# Validate manifests offline
kubectl apply --dry-run=client -f k8s/monitoring/ -R

# Deploy monitoring namespace and stack
kubectl apply -f k8s/monitoring/namespace.yaml
kubectl apply -f k8s/monitoring/
kubectl rollout status deployment/blackbox-exporter deployment/prometheus deployment/grafana -n monitoring --timeout=180s

# Port-forward locally for UI / API verification
kubectl port-forward svc/prometheus 9090:9090 -n monitoring --address 127.0.0.1
kubectl port-forward svc/grafana 3000:3000 -n monitoring --address 127.0.0.1
```

---

## 5. Observed Live Evidence (Minikube)

### 5.1 Dry-Run & Running Monitoring Pods

```text
$ kubectl apply --dry-run=client -f k8s/monitoring/ -R
configmap/blackbox-exporter-config created (dry run)
deployment.apps/blackbox-exporter created (dry run)
service/blackbox-exporter created (dry run)
configmap/grafana-datasources created (dry run)
configmap/grafana-dashboards-provider created (dry run)
configmap/grafana-dashboard-aspirra created (dry run)
deployment.apps/grafana created (dry run)
service/grafana created (dry run)
namespace/monitoring created (dry run)
configmap/prometheus-config created (dry run)
serviceaccount/prometheus created (dry run)
clusterrole.rbac.authorization.k8s.io/prometheus created (dry run)
clusterrolebinding.rbac.authorization.k8s.io/prometheus created (dry run)
deployment.apps/prometheus created (dry run)
service/prometheus created (dry run)

$ kubectl get pods,svc,deployments -n monitoring
NAME                                    READY   STATUS    RESTARTS   AGE
pod/blackbox-exporter-8d76468c9-p2chl   1/1     Running   0          8m
pod/grafana-75c98ccf6-56pkg             1/1     Running   0          3m26s
pod/prometheus-7c79567968-7cc7c         1/1     Running   0          8m

NAME                        TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)          AGE
service/blackbox-exporter   ClusterIP   10.104.177.136   <none>        9115/TCP         8m
service/grafana             NodePort    10.111.248.72    <none>        3000:30300/TCP   8m
service/prometheus          NodePort    10.109.162.51    <none>        9090:30090/TCP   8m

NAME                                READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/blackbox-exporter   1/1     1            1           8m
deployment.apps/grafana             1/1     1            1           8m
deployment.apps/prometheus          1/1     1            1           8m
```

### 5.2 Prometheus Targets, Metrics & Grafana API Verification

All 13 active targets reported `health=up` with no scrape errors, and container CPU/memory metrics were populated for all 9 `aspirra` pods:

```text
=== PROMETHEUS ACTIVE TARGETS ===
aspirra-services-health   | student-service        | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Fstudent-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
aspirra-services-health   | academic-service       | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Facademic-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
aspirra-services-health   | course-service         | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Fcourse-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
aspirra-services-health   | assessment-service     | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Fassessment-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
aspirra-services-health   | goal-planner-service   | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Fgoal-planner-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
aspirra-services-health   | habit-service          | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Fhabit-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
aspirra-services-health   | notification-service   | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Fnotification-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
aspirra-services-health   | skill-service          | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/probe?module=http_2xx&target=http%3A%2F%2Fskill-service.aspirra.svc.cluster.local%3A8080%2Fhealth | err=
blackbox-exporter         | -                      | health=up   | url=http://blackbox-exporter.monitoring.svc.cluster.local:9115/metrics | err=
kubernetes-apiservers     | -                      | health=up   | url=https://192.168.49.2:8443/metrics | err=
kubernetes-cadvisor       | -                      | health=up   | url=https://kubernetes.default.svc:443/api/v1/nodes/minikube/proxy/metrics/cadvisor | err=
kubernetes-nodes          | -                      | health=up   | url=https://kubernetes.default.svc:443/api/v1/nodes/minikube/proxy/metrics | err=
prometheus                | -                      | health=up   | url=http://localhost:9090/metrics | err=

=== PROBE_SUCCESS ===
student-service        -> 1
notification-service   -> 1
skill-service          -> 1
course-service         -> 1
academic-service       -> 1
habit-service          -> 1
goal-planner-service   -> 1
assessment-service     -> 1

=== CONTAINER MEMORY (aspirra) ===
academic-service-d967c6bf5-jgnzd              -> 54.86 MiB
assessment-service-b85cc68c6-r789c            -> 61.66 MiB
course-service-7b5d575cbc-55jzr               -> 73.73 MiB
goal-planner-service-5549db5976-fwhj6         -> 67.55 MiB
habit-service-78ff96cb96-mqrtt                -> 66.98 MiB
notification-service-cddddc489-cswgl          -> 66.76 MiB
aspirra-db-857df9588f-mwhs8                   -> 26.85 MiB
skill-service-fcfffcd7f-8bk8h                 -> 65.59 MiB
student-service-7c7ddc79d9-ctvqc              -> 69.60 MiB

=== CONTAINER CPU RATE (aspirra) ===
CPU series count: 9
academic-service-d967c6bf5-jgnzd              -> 0.000507 cores
assessment-service-b85cc68c6-r789c            -> 0.000508 cores
course-service-7b5d575cbc-55jzr               -> 0.000483 cores
goal-planner-service-5549db5976-fwhj6         -> 0.000323 cores
habit-service-78ff96cb96-mqrtt                -> 0.000546 cores
notification-service-cddddc489-cswgl          -> 0.000606 cores
aspirra-db-857df9588f-mwhs8                   -> 0.011530 cores
skill-service-fcfffcd7f-8bk8h                 -> 0.000456 cores
student-service-7c7ddc79d9-ctvqc              -> 0.000571 cores

=== GRAFANA HEALTH & DASHBOARD ===
Grafana /api/health: {'database': 'ok', 'version': '11.3.1', 'commit': '64b556c137a1d9bcacd19ccb16c4cf138c78ca40'}
Grafana dashboard title: Aspirra Cluster & Services Overview | panels: 9
```

![Prometheus Targets UP](screenshots/prometheus-targets-up.png)

![Grafana Dashboard Healthy](screenshots/grafana-dashboard-healthy.png)

### 5.3 Live Alert Trigger & Recovery Test (`AspirraServiceDown`)

To verify the `AspirraServiceDown` alert rule end-to-end, `skill-service` was scaled to `0` replicas:

```bash
kubectl scale deployment/skill-service --replicas=0 -n aspirra
```

Prometheus detected `probe_success{service="skill-service"} == 0`, entered `pending` at `t+15s`, and transitioned to `firing` at `t+45s`:

```json
{
  "status": "success",
  "data": {
    "alerts": [
      {
        "labels": {
          "alertname": "AspirraServiceDown",
          "instance": "http://skill-service.aspirra.svc.cluster.local:8080/health",
          "job": "aspirra-services-health",
          "service": "skill-service",
          "severity": "critical",
          "team": "aspirra"
        },
        "annotations": {
          "description": "HTTP /health probe to http://skill-service.aspirra.svc.cluster.local:8080/health failed (probe_success == 0) for more than 30s.",
          "summary": "Aspirra service skill-service is down"
        },
        "state": "firing",
        "activeAt": "2026-12-15T14:32:10.59729459Z",
        "value": "0e+00"
      }
    ]
  }
}
```

![Prometheus Alerts Firing](screenshots/prometheus-alerts-firing.png)

![Grafana Dashboard Alert Firing](screenshots/grafana-dashboard-alert-firing.png)

Scaling `skill-service` back to `1` restored `1/1 Running` (`skill-service-fcfffcd7f-lt94h`), returned `probe_success=1` for all 8 services, and cleared active alerts (`{"status": "success", "data": {"alerts": []}}`):

```bash
kubectl scale deployment/skill-service --replicas=1 -n aspirra
kubectl rollout status deployment/skill-service -n aspirra --timeout=90s
# deployment "skill-service" successfully rolled out
```
