# Jenkins (PM2-12)

Local Jenkins controller with the .NET 10 SDK, JDK 21, Git, and the SonarScanner for .NET pre-installed. It runs the `Jenkinsfile` in this repository.

> **Build & pipeline verified (2026-11-28):** `docker compose -f devops/jenkins/docker-compose.yml up -d --build`
> builds and starts `aspirra-jenkins` with .NET SDK `10.0.404`, `dotnet-sonarscanner` `12.1.0`
> (installed in `/opt/dotnet-tools` so the `jenkins` user can run it), and pre-installed Jenkins plugins
> (`workflow-aggregator`, `git`, `junit`, `timestamper`, `credentials-binding`, `plain-credentials`).
> Local pipeline `aspirra-pm2` passed (`SUCCESS`, `188/188` tests, `16` archived artifacts) in `4m 12s`
> on cold Build `#1` and `19.0s` on warm Build `#2`.

## Start

```bash
docker compose -f devops/jenkins/docker-compose.yml up -d --build
```

The controller is then available at http://localhost:8080.

> The setup wizard is disabled by `JAVA_OPTS`; create the initial admin user via
> the `jenkins` container, or start without that option if you prefer the wizard.

## Credentials

| ID | Kind | Purpose |
| --- | --- | --- |
| `sonar-token` | Secret text | SonarCloud token for `dotnet-sonarscanner` |

Add the credential from **Manage Jenkins → Credentials → System → Global credentials**.
If `sonar-token` is missing, the pipeline prints a skip message and completes without Sonar.

## Pipeline job

1. **New Item** → **Pipeline** → name `aspirra-pm2`.
2. Under **Pipeline**, choose **Pipeline script from SCM**.
3. Repository URL: `https://github.com/AIU-SoftWave/Aspirra.git`.
4. Branch: `*/develop`.
5. Script path: `Jenkinsfile`.
6. Save and **Build Now**.

## Stages

1. Checkout (`develop`).
2. `dotnet restore Aspirra.slnx`.
3. `dotnet build Aspirra.slnx -c Release --no-restore`.
4. `dotnet test` with OpenCover coverage and JUnit XML output.
5. SonarScanner begin/build/end when `sonar-token` exists.
6. Archive coverage and JUnit XML artifacts.

## Notes

- The controller image downloads the pinned .NET 10 SDK tarball with `curl --proto '=https' --tlsv1.2 --retry 5` (avoiding `dotnet-install.sh` timeouts and satisfying SonarCloud rule `docker:S6506`) and sets `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1` because the Debian base ships no ICU.
- `dotnet-sonarscanner` is installed into `/opt/dotnet-tools` (`chmod -R a+rX`) so the non-root `jenkins` user can execute it.
- Required Jenkins plugins (`workflow-aggregator`, `git`, `junit`, `timestamper`, `credentials-binding`, `plain-credentials`) are pre-installed via `jenkins-plugin-cli` so `Jenkinsfile` runs out of the box.
- Test results are published with the JUnit plugin; coverage and JUnit XML files are archived for the report.
