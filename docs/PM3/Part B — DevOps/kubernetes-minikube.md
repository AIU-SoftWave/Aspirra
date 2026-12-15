# PM3-04 — Kubernetes Manifests & Minikube Operations

**Issue:** `#86`  
**Branch:** `feature/86-pm3-04-kubernetes`  
**Cluster Runtime:** Minikube `v1.39.0` (`docker` driver, `containerd 2.3.4`, Kubernetes `v1.37.0`)  
**Namespace:** `aspirra`

---

## 1. Architecture Overview

The Aspirra backend runs in the `aspirra` Kubernetes namespace on a single-node Minikube cluster (`1900 MiB` RAM, `2` vCPUs allocated to the node). All 8 implemented .NET 10 ASP.NET Core microservices share a single PostgreSQL 16 instance (`aspirra-db`) while isolating data in service-specific schemas (`student`, `academic`, `course`, `assessment`, `goal_planner`, `habit`, `notification`, `skill`).

### Key Design Choices
- **Configuration & Secrets Separation:** Non-sensitive runtime configuration (`ASPNETCORE_ENVIRONMENT`, `POSTGRES_DB`, `Services__AcademicService`, `Services__AssessmentService`) resides in `ConfigMap/aspirra-config`. Database credentials and `ConnectionStrings__Default` reside in `Secret/aspirra-secrets`, created imperatively in the cluster (with `k8s/secret.example.yaml` committed as a template and `k8s/secret.yaml` gitignored).
- **Stateful Persistence:** `aspirra-db` mounts a `1Gi` `ReadWriteOnce` `PersistentVolumeClaim` (`aspirra-db-pvc`) at `/var/lib/postgresql/data` with `PGDATA=/var/lib/postgresql/data/pgdata` and uses `strategy.type: Recreate` to prevent PVC multi-attach conflicts.
- **Health Probes:**
  - `aspirra-db`: `exec` readiness and liveness probes executing `pg_isready -U "$POSTGRES_USER" -d "$POSTGRES_DB"`.
  - All 8 .NET services: HTTP `GET /health` readiness (`initialDelaySeconds: 10`, `periodSeconds: 5`, `failureThreshold: 6`) and liveness (`initialDelaySeconds: 20`, `periodSeconds: 10`, `failureThreshold: 4`) probes on port `8080`.
- **Resource Sizing for Local Minikube:** Each .NET service requests `50m` CPU / `64Mi` RAM (limits `250m` CPU / `256Mi` RAM), and `aspirra-db` requests `100m` CPU / `128Mi` RAM (limits `500m` CPU / `384Mi` RAM), keeping total cluster requests at `500m` CPU and `640Mi` RAM so all 9 pods plus monitoring add-ons fit comfortably.
- **Service Discovery & Demo Access:** Every service exposes a `ClusterIP` Service on its standard port (`5432` for `aspirra-db`, `8080` for microservices). Inter-service calls resolve via Kubernetes DNS (`http://academic-service:8080`, `http://assessment-service:8080`). Local demo/testing access uses `kubectl port-forward svc/<service> <local-port>:8080 -n aspirra` (or `minikube service`).

---

## 2. Manifest & Compose Inventory

| File | Kind / Purpose | Key Details |
|---|---|---|
| `docker-compose.yml` | Local Compose stack | Added `notification-service` (`5017:8080`) and `skill-service` (`5018:8080`) alongside existing 6 services and `aspirra-db` |
| `.gitignore` | Git ignore rules | Added `k8s/secret.yaml` so untracked local secrets are never committed |
| `k8s/namespace.yaml` | `Namespace` | Creates namespace `aspirra` |
| `k8s/configmap.yaml` | `ConfigMap` (`aspirra-config`) | `ASPNETCORE_ENVIRONMENT=Development`, `POSTGRES_DB=aspirra`, `Services__AcademicService`, `Services__AssessmentService` |
| `k8s/secret.example.yaml` | `Secret` template (`aspirra-secrets`) | Placeholder template for `POSTGRES_USER`, `POSTGRES_PASSWORD`, `ConnectionStrings__Default` |
| `k8s/postgres.yaml` | `PersistentVolumeClaim`, `Deployment`, `Service` | `aspirra-db-pvc` (`1Gi`), `postgres:16` (`Recreate`), `pg_isready` probes, `ClusterIP` `aspirra-db:5432` |
| `k8s/services/student-service.yaml` | `Deployment`, `Service` | `aspirra/student-service:v1.0`, port `8080`, `/health` probes |
| `k8s/services/academic-service.yaml` | `Deployment`, `Service` | `aspirra/academic-service:v1.0`, port `8080`, `/health` probes |
| `k8s/services/course-service.yaml` | `Deployment`, `Service` | `aspirra/course-service:v1.0`, port `8080`, `/health` probes, `Services__AssessmentService` |
| `k8s/services/assessment-service.yaml` | `Deployment`, `Service` | `aspirra/assessment-service:v1.0`, port `8080`, `/health` probes |
| `k8s/services/goal-planner-service.yaml` | `Deployment`, `Service` | `aspirra/goal-planner-service:v1.0`, port `8080`, `/health` probes, `Services__AcademicService` |
| `k8s/services/habit-service.yaml` | `Deployment`, `Service` | `aspirra/habit-service:v1.0`, port `8080`, `/health` probes |
| `k8s/services/notification-service.yaml` | `Deployment`, `Service` | `aspirra/notification-service:v1.0`, port `8080`, `/health` probes, `Services__AssessmentService` |
| `k8s/services/skill-service.yaml` | `Deployment`, `Service` | `aspirra/skill-service:v1.0`, port `8080`, `/health` probes |

---

## 3. Setup & Deployment Procedure

```bash
# 1. Start Minikube
minikube start

# 2. Build all 8 service images (:v1.0) and load images into Minikube containerd
docker build -t aspirra/student-service:v1.0 src/Services/StudentService
docker build -t aspirra/academic-service:v1.0 src/Services/AcademicService
docker build -t aspirra/course-service:v1.0 src/Services/CourseService
docker build -t aspirra/assessment-service:v1.0 src/Services/AssessmentService
docker build -t aspirra/goal-planner-service:v1.0 src/Services/GoalPlannerService
docker build -t aspirra/habit-service:v1.0 src/Services/HabitService
docker build -t aspirra/notification-service:v1.0 src/Services/NotificationService
docker build -t aspirra/skill-service:v1.0 src/Services/SkillService

for img in postgres:16 \
  aspirra/student-service:v1.0 aspirra/academic-service:v1.0 \
  aspirra/course-service:v1.0 aspirra/assessment-service:v1.0 \
  aspirra/goal-planner-service:v1.0 aspirra/habit-service:v1.0 \
  aspirra/notification-service:v1.0 aspirra/skill-service:v1.0; do
  minikube image load "$img"
done

# 3. Validate manifests
kubectl apply --dry-run=client -f k8s/ -R

# 4. Create namespace & imperative secret, then apply manifests
kubectl apply -f k8s/namespace.yaml
kubectl create secret generic aspirra-secrets -n aspirra \
  --from-literal=POSTGRES_USER=aspirra_user \
  --from-literal=POSTGRES_PASSWORD='<local-password>' \
  --from-literal='ConnectionStrings__Default=Host=aspirra-db;Port=5432;Database=aspirra;Username=aspirra_user;Password=<local-password>'
kubectl apply -f k8s/configmap.yaml -f k8s/postgres.yaml -f k8s/services/
```

---

## 4. Observed Verification & Operational Evidence

### 4.1 Manifest Validation (`kubectl apply --dry-run=client -f k8s/ -R`)

```text
configmap/aspirra-config created (dry run)
namespace/aspirra created (dry run)
persistentvolumeclaim/aspirra-db-pvc created (dry run)
deployment.apps/aspirra-db created (dry run)
service/aspirra-db created (dry run)
secret/aspirra-secrets created (dry run)
deployment.apps/academic-service created (dry run)
service/academic-service created (dry run)
deployment.apps/assessment-service created (dry run)
service/assessment-service created (dry run)
deployment.apps/course-service created (dry run)
service/course-service created (dry run)
deployment.apps/goal-planner-service created (dry run)
service/goal-planner-service created (dry run)
deployment.apps/habit-service created (dry run)
service/habit-service created (dry run)
deployment.apps/notification-service created (dry run)
service/notification-service created (dry run)
deployment.apps/skill-service created (dry run)
service/skill-service created (dry run)
deployment.apps/student-service created (dry run)
service/student-service created (dry run)
```

### 4.2 Initial Rollout, ConfigMap, Secret, PVC, Pods, Services & Deployments

```text
$ kubectl get configmap,secret,pvc -n aspirra
NAME                         DATA   AGE
configmap/aspirra-config     4      25s
configmap/kube-root-ca.crt   1      25s

NAME                     TYPE     DATA   AGE
secret/aspirra-secrets   Opaque   3      25s

NAME                                   STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   VOLUMEATTRIBUTESCLASS   AGE
persistentvolumeclaim/aspirra-db-pvc   Bound    pvc-341bdb0e-5b1d-40f6-b518-0b01e01d81a1   1Gi        RWO            standard       <unset>                 25s
```

```text
$ kubectl get pods,svc,deployments -n aspirra
NAME                                        READY   STATUS    RESTARTS   AGE
pod/academic-service-d967c6bf5-vhhw4        1/1     Running   0          12s
pod/aspirra-db-857df9588f-mwhs8             1/1     Running   0          12s
pod/assessment-service-b85cc68c6-r789c      1/1     Running   0          12s
pod/course-service-7b5d575cbc-55jzr         1/1     Running   0          12s
pod/goal-planner-service-5549db5976-fwhj6   1/1     Running   0          12s
pod/habit-service-78ff96cb96-mqrtt          1/1     Running   0          12s
pod/notification-service-cddddc489-cswgl    1/1     Running   0          12s
pod/skill-service-fcfffcd7f-8bk8h           1/1     Running   0          12s
pod/student-service-7c7ddc79d9-ctvqc        1/1     Running   0          11s

NAME                           TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)    AGE
service/academic-service       ClusterIP   10.109.144.24    <none>        8080/TCP   12s
service/aspirra-db             ClusterIP   10.105.222.75    <none>        5432/TCP   12s
service/assessment-service     ClusterIP   10.107.168.176   <none>        8080/TCP   12s
service/course-service         ClusterIP   10.105.74.57     <none>        8080/TCP   12s
service/goal-planner-service   ClusterIP   10.108.204.231   <none>        8080/TCP   12s
service/habit-service          ClusterIP   10.101.190.176   <none>        8080/TCP   12s
service/notification-service   ClusterIP   10.104.231.70    <none>        8080/TCP   12s
service/skill-service          ClusterIP   10.97.120.209    <none>        8080/TCP   12s
service/student-service        ClusterIP   10.103.62.59     <none>        8080/TCP   12s

NAME                                   READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/academic-service       1/1     1            1           12s
deployment.apps/aspirra-db             1/1     1            1           12s
deployment.apps/assessment-service     1/1     1            1           12s
deployment.apps/course-service         1/1     1            1           12s
deployment.apps/goal-planner-service   1/1     1            1           12s
deployment.apps/habit-service          1/1     1            1           12s
deployment.apps/notification-service   1/1     1            1           12s
deployment.apps/skill-service          1/1     1            1           12s
deployment.apps/student-service        1/1     1            1           12s
```

### 4.3 HTTP `/health` Probe Verification via `kubectl port-forward`

```text
student-service -> {"status":"healthy"} (HTTP 200)
academic-service -> {"status":"healthy"} (HTTP 200)
course-service -> {"status":"healthy"} (HTTP 200)
assessment-service -> {"status":"healthy"} (HTTP 200)
goal-planner-service -> {"status":"healthy"} (HTTP 200)
habit-service -> {"status":"healthy"} (HTTP 200)
notification-service -> {"status":"healthy"} (HTTP 200)
skill-service -> {"status":"healthy"} (HTTP 200)
```

### 4.4 Scaling Operation (`academic-service`: 1 -> 3 -> 1)

```text
$ kubectl scale deployment/academic-service --replicas=3 -n aspirra
deployment.apps/academic-service scaled

$ kubectl rollout status deployment/academic-service -n aspirra --timeout=120s
Waiting for deployment "academic-service" rollout to finish: 1 of 3 updated replicas are available...
Waiting for deployment "academic-service" rollout to finish: 2 of 3 updated replicas are available...
deployment "academic-service" successfully rolled out

$ kubectl get pods -l app=academic-service -n aspirra
NAME                               READY   STATUS    RESTARTS   AGE
academic-service-d967c6bf5-lq284   1/1     Running   0          11s
academic-service-d967c6bf5-pc79p   1/1     Running   0          11s
academic-service-d967c6bf5-vhhw4   1/1     Running   0          44s

$ kubectl scale deployment/academic-service --replicas=1 -n aspirra
deployment.apps/academic-service scaled

$ kubectl rollout status deployment/academic-service -n aspirra --timeout=120s
deployment "academic-service" successfully rolled out

$ kubectl get pods -l app=academic-service -n aspirra
NAME                               READY   STATUS        RESTARTS   AGE
academic-service-d967c6bf5-lq284   1/1     Terminating   0          11s
academic-service-d967c6bf5-pc79p   1/1     Terminating   0          11s
academic-service-d967c6bf5-vhhw4   1/1     Running       0          44s
```

### 4.5 Rolling Update (`academic-service`: `:v1.0` -> `:v1.1`)

```text
$ docker tag aspirra/academic-service:v1.0 aspirra/academic-service:v1.1
$ minikube image load aspirra/academic-service:v1.1

$ kubectl set image deployment/academic-service academic-service=aspirra/academic-service:v1.1 -n aspirra
deployment.apps/academic-service image updated

$ kubectl rollout status deployment/academic-service -n aspirra --timeout=120s
Waiting for deployment "academic-service" rollout to finish: 1 old replicas are pending termination...
Waiting for deployment "academic-service" rollout to finish: 1 old replicas are pending termination...
deployment "academic-service" successfully rolled out

$ kubectl rollout history deployment/academic-service -n aspirra
deployment.apps/academic-service 
REVISION  CHANGE-CAUSE
1         <none>
2         <none>

$ kubectl get pods -l app=academic-service -n aspirra
NAME                                READY   STATUS        RESTARTS   AGE
academic-service-5f6c8d8c78-vrskv   1/1     Running       0          11s
academic-service-d967c6bf5-vhhw4    1/1     Terminating   0          76s

$ kubectl describe deployment/academic-service -n aspirra | grep Image
    Image:      aspirra/academic-service:v1.1
```

### 4.6 Rollback (`academic-service`: `:v1.1` -> `:v1.0`)

```text
$ kubectl rollout undo deployment/academic-service -n aspirra
deployment.apps/academic-service rolled back

$ kubectl rollout status deployment/academic-service -n aspirra --timeout=120s
Waiting for deployment "academic-service" rollout to finish: 1 old replicas are pending termination...
Waiting for deployment "academic-service" rollout to finish: 1 old replicas are pending termination...
deployment "academic-service" successfully rolled out

$ kubectl rollout history deployment/academic-service -n aspirra
deployment.apps/academic-service 
REVISION  CHANGE-CAUSE
2         <none>
3         <none>

$ kubectl describe deployment/academic-service -n aspirra | grep Image
    Image:      aspirra/academic-service:v1.0

$ kubectl port-forward svc/academic-service 18082:8080 -n aspirra &
$ curl -sS -w " (HTTP %{http_code})\n" http://127.0.0.1:18082/health
{"status":"healthy"} (HTTP 200)
```

### 4.7 Final Running Cluster State

```text
$ minikube status
minikube
type: Control Plane
host: Running
kubelet: Running
apiserver: Running
kubeconfig: Configured

$ kubectl get pods,svc,deployments -n aspirra
NAME                                        READY   STATUS    RESTARTS   AGE
pod/academic-service-d967c6bf5-jgnzd        1/1     Running   0          24s
pod/aspirra-db-857df9588f-mwhs8             1/1     Running   0          100s
pod/assessment-service-b85cc68c6-r789c      1/1     Running   0          100s
pod/course-service-7b5d575cbc-55jzr         1/1     Running   0          100s
pod/goal-planner-service-5549db5976-fwhj6   1/1     Running   0          100s
pod/habit-service-78ff96cb96-mqrtt          1/1     Running   0          100s
pod/notification-service-cddddc489-cswgl    1/1     Running   0          100s
pod/skill-service-fcfffcd7f-8bk8h           1/1     Running   0          100s
pod/student-service-7c7ddc79d9-ctvqc        1/1     Running   0          99s

NAME                           TYPE        CLUSTER-IP       EXTERNAL-IP   PORT(S)    AGE
service/academic-service       ClusterIP   10.109.144.24    <none>        8080/TCP   100s
service/aspirra-db             ClusterIP   10.105.222.75    <none>        5432/TCP   100s
service/assessment-service     ClusterIP   10.107.168.176   <none>        8080/TCP   100s
service/course-service         ClusterIP   10.105.74.57     <none>        8080/TCP   100s
service/goal-planner-service   ClusterIP   10.108.204.231   <none>        8080/TCP   100s
service/habit-service          ClusterIP   10.101.190.176   <none>        8080/TCP   100s
service/notification-service   ClusterIP   10.104.231.70    <none>        8080/TCP   100s
service/skill-service          ClusterIP   10.97.120.209    <none>        8080/TCP   100s
service/student-service        ClusterIP   10.103.62.59     <none>        8080/TCP   100s

NAME                                   READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/academic-service       1/1     1            1           100s
deployment.apps/aspirra-db             1/1     1            1           100s
deployment.apps/assessment-service     1/1     1            1           100s
deployment.apps/course-service         1/1     1            1           100s
deployment.apps/goal-planner-service   1/1     1            1           100s
deployment.apps/habit-service          1/1     1            1           100s
deployment.apps/notification-service   1/1     1            1           100s
deployment.apps/skill-service          1/1     1            1           100s
deployment.apps/student-service        1/1     1            1           100s
```

---

## 5. Suggested GUI / Report Screenshots (Optional)

If screenshots are needed for the final `.docx`/`.pdf` milestone report:
1. Terminal capture of `kubectl get pods,svc,deployments -n aspirra` showing all 9 pods `1/1 Running` (`0` restarts).
2. Terminal captures of the scaling (`3/3` replicas), rolling update (`:v1.1`), and rollback (`:v1.0`) outputs.
3. Optional `minikube dashboard` view filtered to namespace `aspirra`.
