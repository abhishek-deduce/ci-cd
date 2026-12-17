# Conversation context: learning local CI/CD

## User's goal and preferences

- The user created this repository to learn CI/CD and wants explanations as they build it.
- The intended runtime host is the user's own computer, with Docker already running there. The user describes this as dummy/local hosting for now.
- The desired outcome is for a push to the `main` branch to lead to an updated app running in Docker on that same computer.
- The user initially said not to perform actions, then explicitly requested a `context/` directory and Markdown file and asked for teaching. Workspace edits to create that context file are therefore authorized. The user has not asked to install/configure a runner, edit pipeline files, or start/stop containers.
- Explain concepts and steps clearly, at a beginner-friendly pace. Do not imply Docker independently watches GitHub; distinguish CI, image build, and deployment.

## Workspace and observed project state

- Workspace: `/home/geoserver-5-200/Desktop/0Projects/ci-cd`.
- Branch was `main`, clean relative to `origin/main` when inspected.
- Project is a small FastAPI application:
  - `app.py` defines `/`, `/health`, and `/products` endpoints.
  - `test_app.py` contains three API tests.
  - `requirements.txt` lists the Python dependencies.
  - `Dockerfile` uses `python:3.12-slim`, installs requirements, copies `app.py`, and starts Uvicorn on `0.0.0.0:8000`.
- `.github/workflows/ci.yml` currently runs on pushes to `main` and pull requests targeting `main`. Its `test` job uses `ubuntu-latest`, checks out the code, sets up Python 3.12, installs requirements, and runs `pytest -v`.
- No Docker Compose file was present when inspected.
- Docker was reported as running by the user; it was not started, stopped, or otherwise changed in this conversation.

## Current teaching direction

For a local deployment with GitHub Actions, the simplest learning architecture is:

1. Keep CI tests on GitHub's hosted runner (`ubuntu-latest`).
2. Register the user's computer as a GitHub Actions self-hosted runner.
3. Add a deployment job that runs only after tests pass and only for a push to `main`.
4. In that job, check out the code on the local runner and build/recreate the app using the local Docker engine. A registry is not required when building and running on the same machine.
5. A `compose.yaml` plus `docker compose up -d --build` is a clear beginner-friendly way to rebuild and update the service. The current repo does not yet have that Compose file.

The runner must be online and able to make an outbound connection to GitHub when a job is queued; GitHub does not need to connect inbound to the user's machine. The local service can be reached at `http://localhost:8000` and, if network binding/firewall permits, by other devices on the LAN. Public internet access is a separate networking/deployment concern.

Use a self-hosted runner carefully: workflow code runs directly on the host and can affect the machine. Keep the repository and workflow trusted, and do not route untrusted pull-request jobs to the local runner. GitHub's documentation especially warns about self-hosted runners on public repositories.

## Still unknown

- Whether the Git repository is hosted on GitHub (the existing workflow syntax strongly suggests GitHub Actions, but hosting was not independently confirmed).
- The computer's operating system and whether Docker is Docker Desktop or a Linux Docker Engine.
- Whether the repository is public or private.
- Whether the user wants to follow commands manually as a lesson first or wants help making the config changes after understanding them.

## References consulted for current GitHub Actions behavior

- GitHub Docs, using self-hosted runners in a workflow: https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/use-in-a-workflow
- GitHub Docs, adding self-hosted runners (including repository/public-repo warning): https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/add-runners
- GitHub Docs, self-hosted runner requirements: https://docs.github.com/en/actions/reference/runners/self-hosted-runners
