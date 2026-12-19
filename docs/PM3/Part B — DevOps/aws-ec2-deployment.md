# PM3-06 — AWS EC2 Automated Deployment with Manual Approval

**Issue:** `AIU-SoftWave/Aspirra#87` (`PM3-06`, 10 marks)  
**Workflows & Files:**
- [`.github/workflows/ci.yml`](../../../.github/workflows/ci.yml)
- [`Jenkinsfile`](../../../Jenkinsfile)
- [`docker-compose.prod.yml`](../../../docker-compose.prod.yml)
- [`devops/aws/provision-ec2.sh`](../../../devops/aws/provision-ec2.sh)

## 1. Deployment Pipeline Architecture

Both CI/CD pipelines build, test, analyze, package, and deploy all 8 implemented Aspirra microservices (`student-service`, `academic-service`, `course-service`, `assessment-service`, `goal-planner-service`, `habit-service`, `notification-service`, and `skill-service`) behind a mandatory manual approval gate before updating the AWS EC2 host.

```mermaid
flowchart LR
    A["Push to main / develop"] --> B["Test & Coverage"]
    B --> C["SonarCloud Quality Gate"]
    B --> D["Build & Push 8 GHCR Images"]
    C --> E{"Manual Approval Gate\n(GitHub Environment: production\n/ Jenkins input)"}
    D --> E
    E -- "Approved" --> F["SSH Deploy docker-compose.prod.yml\nPull & Restart Containers"]
    F --> G["Post-Deploy /health Check\n(Ports 5011–5018)"]
```

## 2. GitHub Actions (`deploy-ec2` Job)

In `.github/workflows/ci.yml`:

1. **Full 8-service GHCR matrix:** The `docker` job builds and pushes `student-service`, `academic-service`, `course-service`, `assessment-service`, `goal-planner-service`, `habit-service`, `notification-service`, and `skill-service` to `ghcr.io/aiu-softwave/aspirra/<service>:latest` and `:<sha>`.
2. **Branch & dependency guard:** The `deploy-ec2` job runs only on `push` events to `main` or `develop` after `test`, `sonar`, and `docker` succeed (`needs: [test, sonar, docker]`).
3. **Manual approval gate:** `environment: production` pauses the workflow before executing `deploy-ec2` until a configured Required Reviewer approves the deployment in the GitHub Actions UI.
4. **Secret validation & ephemeral key handling:** After approval, the job verifies `EC2_HOST`, `EC2_USER`, and `EC2_SSH_KEY` are set (failing explicitly if missing), writes the key to a `mktemp` file with `chmod 600` and an `EXIT` cleanup trap, copies `docker-compose.prod.yml` to `~/aspirra/`, logs into `ghcr.io` over `--password-stdin` without logging secrets, runs `docker compose -f docker-compose.prod.yml pull && docker compose -f docker-compose.prod.yml up -d --remove-orphans`, and verifies HTTP `200` from `/health` across ports `5011`–`5018`.

### GitHub Environment & Secrets Setup

1. Open **Repository Settings → Environments → New environment** and name it `production`.
2. Enable **Required reviewers** and add the reviewer(s) responsible for approving EC2 deployments.
3. Add the following secrets (under the `production` environment or repository secrets):
   - `EC2_HOST` — Public IPv4 or DNS name of the EC2 instance.
   - `EC2_USER` — SSH user (`ec2-user` for Amazon Linux 2023, `ubuntu` for Ubuntu).
   - `EC2_SSH_KEY` — Private PEM/OpenSSH key matching the EC2 instance key pair.

## 3. Jenkins Pipeline (`Manual Approval` & `Deploy to AWS EC2`)

In `Jenkinsfile`, two stages follow `Archive` (gated to non-PR builds on `main` or `develop`, plus standalone Pipeline-from-SCM jobs):

1. **`Manual Approval`:** Pauses execution with a 30-minute timeout using `input message: 'Approve deployment to AWS EC2?', ok: 'Deploy'`.
2. **`Deploy to AWS EC2`:** Binds Jenkins Secret text credentials (`ec2-host`, `ec2-user`, `ec2-ssh-key`) via `withCredentials`, deploys `docker-compose.prod.yml` over SSH/SCP, restarts the containers, and checks `/health` on ports `5011`–`5018`. When those credentials are absent on a local Jenkins controller, the stage skips cleanly with a notice—matching the existing `SonarQube` stage behavior—while still failing the build if credentials are bound and deployment or health verification fails.

## 4. Production Compose Stack (`docker-compose.prod.yml`)

`docker-compose.prod.yml` runs `postgres:16` (`aspirra-db`) and all 8 GHCR service images with `restart: unless-stopped`, internal `aspirra-network` DNS, cross-service URLs (`Services__AssessmentService`, `Services__AcademicService`), and container `healthcheck` probes:

| Service | Container | Host Port | Image |
| --- | --- | ---: | --- |
| `aspirra-db` | `aspirra-db` | internal `5432` | `postgres:16` |
| `student-service` | `aspirra-student-service` | `5011` | `ghcr.io/aiu-softwave/aspirra/student-service:latest` |
| `academic-service` | `aspirra-academic-service` | `5012` | `ghcr.io/aiu-softwave/aspirra/academic-service:latest` |
| `course-service` | `aspirra-course-service` | `5013` | `ghcr.io/aiu-softwave/aspirra/course-service:latest` |
| `assessment-service` | `aspirra-assessment-service` | `5014` | `ghcr.io/aiu-softwave/aspirra/assessment-service:latest` |
| `goal-planner-service` | `aspirra-goal-planner-service` | `5015` | `ghcr.io/aiu-softwave/aspirra/goal-planner-service:latest` |
| `habit-service` | `aspirra-habit-service` | `5016` | `ghcr.io/aiu-softwave/aspirra/habit-service:latest` |
| `notification-service` | `aspirra-notification-service` | `5017` | `ghcr.io/aiu-softwave/aspirra/notification-service:latest` |
| `skill-service` | `aspirra-skill-service` | `5018` | `ghcr.io/aiu-softwave/aspirra/skill-service:latest` |

## 5. EC2 Provisioning (`devops/aws/provision-ec2.sh`)

`devops/aws/provision-ec2.sh` idempotently provisions a free-tier `t3.micro` (or `t2.micro`) Amazon Linux 2023 (or Ubuntu 24.04) instance:

- Verifies AWS CLI authentication via `aws sts get-caller-identity`.
- Creates or reuses an `ed25519` key pair saved only to `~/.ssh/aspirra-ec2-key.pem` (`chmod 600`).
- Creates or reuses security group `aspirra-ec2-sg` opening TCP `22`, `80`, and `5011`–`5018`.
- Bootstraps a 2 GiB swapfile, Docker Engine, and Docker Compose v2 (`curl --proto '=https' --tlsv1.2` compliant with SonarCloud `docker:S6506`).

### AWS Learner Lab EC2 Provisioning & Live Deployment (Verified)

Provisioned on AWS Learner Lab (`us-east-1`) using `./devops/aws/provision-ec2.sh` and deployed end-to-end via GitHub Actions:

- **Instance ID:** `i-0c3410463e26e0e6c` (`t3.micro`, Amazon Linux 2023 `ami-077b05da33b42e8ba`)
- **Public IP:** `54.152.67.108` (`SSH User: ec2-user`)
- **Security Group:** `sg-0a8e5297954f44509` (TCP `22`, `80`, `5011`–`5018`)
- **Host Runtime Verified via SSH:** `Docker version 25.0.14`, `Docker Compose version v5.8.1`, `2.0Gi` `/swapfile` active
- **GitHub Environment `production`:** Created and verified with Required Reviewer **`AbooSalh`**
- **GitHub Secrets Configured:** `EC2_HOST`, `EC2_USER`, `EC2_SSH_KEY` (alongside `SONAR_TOKEN`)

## 6. Live Pipeline & EC2 Verification Evidence

- **GitHub Actions Run:** [`49596238336`](https://github.com/AIU-SoftWave/Aspirra/actions/runs/49596238336) (branch `develop`, commit `6fe4fbf28f3aa3b43a2204b413ed392a3d6e4798`)
- **Pipeline Progression:**
  1. `test` (`190/190` passed) → `sonar` (SonarCloud Quality Gate **Passed**) + `docker` (`8/8` images pushed to GHCR)
  2. `Deploy to AWS EC2 (Manual Approval)` paused in **`waiting`** state on GitHub Environment `production` (Deployment ID `8574674471`)
  3. Approved by `AbooSalh` (`"Approved live AWS EC2 deployment for CSE454 PM3 (#87)."`) → `deploy-ec2` completed with **`success`**

```text
$ ssh -i ~/.ssh/aspirra-ec2-key.pem ec2-user@54.152.67.108 'cd ~/aspirra && docker compose -f docker-compose.prod.yml ps --format "table {{.Name}}\t{{.Status}}\t{{.Ports}}"'
NAME                           STATUS                    PORTS
aspirra-academic-service       Up 25 seconds (healthy)   0.0.0.0:5012->8080/tcp, [::]:5012->8080/tcp
aspirra-assessment-service     Up 26 seconds (healthy)   0.0.0.0:5014->8080/tcp, [::]:5014->8080/tcp
aspirra-course-service         Up 23 seconds (healthy)   0.0.0.0:5013->8080/tcp, [::]:5013->8080/tcp
aspirra-db                     Up 33 seconds (healthy)   5432/tcp
aspirra-goal-planner-service   Up 21 seconds (healthy)   0.0.0.0:5015->8080/tcp, [::]:5015->8080/tcp
aspirra-habit-service          Up 27 seconds (healthy)   0.0.0.0:5016->8080/tcp, [::]:5016->8080/tcp
aspirra-notification-service   Up 22 seconds (healthy)   0.0.0.0:5017->8080/tcp, [::]:5017->8080/tcp
aspirra-skill-service          Up 27 seconds (healthy)   0.0.0.0:5018->8080/tcp, [::]:5018->8080/tcp
aspirra-student-service        Up 28 seconds (healthy)   0.0.0.0:5011->8080/tcp, [::]:5011->8080/tcp

$ for port in 5011 5012 5013 5014 5015 5016 5017 5018; do curl -fsS "http://54.152.67.108:${port}/health"; echo; done
http://54.152.67.108:5011/health -> {"status":"healthy"}
http://54.152.67.108:5012/health -> {"status":"healthy"}
http://54.152.67.108:5013/health -> {"status":"healthy"}
http://54.152.67.108:5014/health -> {"status":"healthy"}
http://54.152.67.108:5015/health -> {"status":"healthy"}
http://54.152.67.108:5016/health -> {"status":"healthy"}
http://54.152.67.108:5017/health -> {"status":"healthy"}
http://54.152.67.108:5018/health -> {"status":"healthy"}
```
