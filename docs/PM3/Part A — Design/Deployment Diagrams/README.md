# PM3-03 — UML 2.x Deployment Diagram

**Issue:** `#89` (`PM3-03`)  
**Diagram Source:** [`aspirra-deployment-diagram.puml`](./aspirra-deployment-diagram.puml)  
**Rendered Output:** [`aspirra-deployment-diagram.png`](./aspirra-deployment-diagram.png)

![Aspirra UML 2.x Deployment Diagram](./aspirra-deployment-diagram.png)

---

## 1. 1:1 Correspondence Mapping (Diagram Elements -> Repository Sources)

Every Kubernetes resource, configuration artifact, probe, port, and CI/CD target in the deployment diagram maps directly to its source definition in the repository:

| Diagram Element | UML Stereotype / Kind | Key Configuration (Ports, Images, Probes, Storage) | Source File(s) |
|---|---|---|---|
| `Minikube Cluster` | `<<Kubernetes Cluster>>` (`node`) | Minikube `v1.39.0`, `docker` driver, `containerd 2.3.4`, Kubernetes `v1.37.0`, `2` vCPU / `1900 MiB` RAM | [`docs/PM3/Part B — DevOps/kubernetes-minikube.md`](../../Part%20B%20%E2%80%94%20DevOps/kubernetes-minikube.md) |
| `namespace: aspirra` | `<<Namespace>>` (`node`) | Logical isolation boundary (`app.kubernetes.io/part-of: aspirra`) | [`k8s/namespace.yaml`](../../../../k8s/namespace.yaml) |
| `aspirra-config` | `<<ConfigMap>>` (`artifact`) | `ASPNETCORE_ENVIRONMENT=Development`, `POSTGRES_DB=aspirra`, `Services__AcademicService=http://academic-service:8080`, `Services__AssessmentService=http://assessment-service:8080` | [`k8s/configmap.yaml`](../../../../k8s/configmap.yaml) |
| `aspirra-secrets` | `<<Secret>>` (`artifact`) | `Opaque` secret: `POSTGRES_USER`, `POSTGRES_PASSWORD`, `ConnectionStrings__Default` | [`k8s/secret.example.yaml`](../../../../k8s/secret.example.yaml) |
| `aspirra-db-pvc` | `<<PVC>>` (`artifact`) | `ReadWriteOnce`, `1Gi`, mounted at `/var/lib/postgresql/data` | [`k8s/postgres.yaml`](../../../../k8s/postgres.yaml) |
| `aspirra-db` (Service & Deployment) | `<<Service>>` + `<<Deployment>>` + `database` | `ClusterIP :5432`, `replicas: 1`, `strategy: Recreate`, `postgres:16`, `PGDATA=/var/lib/postgresql/data/pgdata`, `exec pg_isready` readiness (`5s/5s/3s/6`) & liveness (`15s/10s/3s/3`), `100m/128Mi`–`500m/384Mi`, 8 schemas (`student`, `academic`, `course`, `assessment`, `goal_planner`, `habit`, `notification`, `skill`) | [`k8s/postgres.yaml`](../../../../k8s/postgres.yaml) |
| `student-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/student-service:v1.0`, `GET /health :8080` readiness (`10s/5s/3s/6`) & liveness (`20s/10s/3s/4`), `50m/64Mi`–`250m/256Mi` | [`k8s/services/student-service.yaml`](../../../../k8s/services/student-service.yaml) |
| `academic-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/academic-service:v1.0`, `GET /health :8080` (10s/20s), `50m/64Mi`–`250m/256Mi` | [`k8s/services/academic-service.yaml`](../../../../k8s/services/academic-service.yaml) |
| `course-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/course-service:v1.0`, `GET /health :8080` (10s/20s), `50m/64Mi`–`250m/256Mi`, injects `Services__AssessmentService` | [`k8s/services/course-service.yaml`](../../../../k8s/services/course-service.yaml) |
| `assessment-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/assessment-service:v1.0`, `GET /health :8080` (10s/20s), `50m/64Mi`–`250m/256Mi` | [`k8s/services/assessment-service.yaml`](../../../../k8s/services/assessment-service.yaml) |
| `goal-planner-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/goal-planner-service:v1.0`, `GET /health :8080` (10s/20s), `50m/64Mi`–`250m/256Mi`, injects `Services__AcademicService` | [`k8s/services/goal-planner-service.yaml`](../../../../k8s/services/goal-planner-service.yaml) |
| `habit-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/habit-service:v1.0`, `GET /health :8080` (10s/20s), `50m/64Mi`–`250m/256Mi` | [`k8s/services/habit-service.yaml`](../../../../k8s/services/habit-service.yaml) |
| `notification-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/notification-service:v1.0`, `GET /health :8080` (10s/20s), `50m/64Mi`–`250m/256Mi`, injects `Services__AssessmentService` | [`k8s/services/notification-service.yaml`](../../../../k8s/services/notification-service.yaml) |
| `skill-service` | `<<Service>>` + `<<Deployment>>` + `<<Container Image>>` | `ClusterIP :8080`, `replicas: 1`, `aspirra/skill-service:v1.0`, `GET /health :8080` (10s/20s), `50m/64Mi`–`250m/256Mi` | [`k8s/services/skill-service.yaml`](../../../../k8s/services/skill-service.yaml) |
| `namespace: monitoring` (`prometheus`, `blackbox-exporter`, `grafana`) | `<<Namespace>>` + `<<Deployment>>` | `prometheus` (`prom/prometheus:v2.55.1`, NodePort `:9090` / `:30090`, `AspirraServiceDown` alert), `blackbox-exporter` (`prom/blackbox-exporter:v0.25.0`, ClusterIP `:9115`), `grafana` (`grafana/grafana:11.3.1`, NodePort `:3000` / `:30300`, 9-panel dashboard) | [`k8s/monitoring/`](../../../../k8s/monitoring/namespace.yaml) ([`prometheus-config.yaml`](../../../../k8s/monitoring/prometheus-config.yaml), [`prometheus-deployment.yaml`](../../../../k8s/monitoring/prometheus-deployment.yaml), [`blackbox-exporter.yaml`](../../../../k8s/monitoring/blackbox-exporter.yaml), [`grafana.yaml`](../../../../k8s/monitoring/grafana.yaml)) |
| `GitHub Actions` (`.github/workflows/ci.yml`) | `<<CI/CD Runner>>` + `<<Workflow>>` | Restores, builds & tests `Aspirra.slnx`, runs SonarCloud (`AIU-SoftWave_Aspirra`), pushes Docker images via Buildx | [`.github/workflows/ci.yml`](../../../../.github/workflows/ci.yml) |
| `GitHub Container Registry (ghcr.io)` | `<<Container Registry>>` + `<<Container Image>>` | `ghcr.io/aiu-softwave/aspirra/<service>:latest` & `:<sha>` | [`.github/workflows/ci.yml`](../../../../.github/workflows/ci.yml) |
| `AWS EC2 Host` (`docker-compose.prod.yml`) | `<<Cloud Host>>` + `<<Execution Environment>>` | `t3.micro` (TCP `22`, `80`, `5011`–`5018`), Docker Compose v2 running 8 GHCR containers (`5011`–`5018:8080`) + `aspirra-db` (`postgres:16`, `:5432`) + `aspirra_db_data` volume | [`docker-compose.prod.yml`](../../../../docker-compose.prod.yml) & [`devops/aws/provision-ec2.sh`](../../../../devops/aws/provision-ec2.sh) |

---

## 2. Render & Verification

- Rendered using `~/.local/bin/plantuml` (`PlantUML 1.2026.10`) with exit code `0` and zero syntax warnings.
- Output dimensions: `2210 x 2792` px (within PlantUML's `4096` px limit).
- Visually inspected `aspirra-deployment-diagram.png` to confirm legible labels, non-overlapping borders, and accurate UML 2.x deployment notation (`node`, `artifact`, `database`, `component`, `port`).
