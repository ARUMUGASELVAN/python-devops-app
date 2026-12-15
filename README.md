\# Python DevOps Application



\## Project Overview

A simple Python application that performs a basic health check and verifies its functionality using automated testing and CI/CD.



This project demonstrates fundamental DevOps practices including version control, automated testing, continuous integration, and Docker containerization.



\## Features

\- Python application health check

\- Automated testing using Pytest

\- Continuous Integration using GitHub Actions

\- Docker image creation and container execution

\- Automated test execution inside Docker containers



\## Technologies Used

\- Python 3.11

\- Pytest

\- Git and GitHub

\- GitHub Actions

\- Docker

\- Docker Desktop

\- WSL 2



\## Project Structure



```text

python-devops-app/

│

├── app.py

├── test\_app.py

├── Dockerfile

├── README.md

│

└── .github/

&#x20;   └── workflows/

&#x20;       └── python-tests.yml

```



\## Run Locally



Install the testing dependency:



```bash

python -m pip install pytest

```



Run the application:



```bash

python app.py

```



Run automated tests:



```bash

python -m pytest -v

```



\## Docker Setup



Build the Docker image:



```bash

docker build -t python-devops-app .

```



Run the application inside a container:



```bash

docker run --rm python-devops-app

```



Run tests inside the Docker container:



```bash

docker run --rm --entrypoint python python-devops-app -m pytest -v

```



\## CI/CD Pipeline – GitHub Actions



The project uses GitHub Actions to automate Python testing.



Workflow configuration:

\- Trigger: Push and Pull Request to the main branch.

\- Runner: Ubuntu Latest.

\- Python version: 3.11.

\- Testing framework: Pytest.

\- Test command: `python -m pytest -v`.



\## Project Outcomes



\- Created and executed a Python Docker image.

\- Successfully ran the application inside a Docker container.

\- Verified automated tests using Pytest.

\- Configured a GitHub Actions CI workflow.

\- Practiced Git version control and repository management.



\## Author



Arumugha Selvan M



GitHub: https://github.com/ARUMUGASELVAN

