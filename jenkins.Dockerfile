
FROM jenkins/jenkins:lts-jdk21

USER root

RUN apt-get update && \
    apt-get install -y docker.io python3-venv && \
    rm -rf /var/lib/apt/lists/*

RUN groupadd -g 986 docker-host || true

RUN usermod -aG docker-host jenkins

USER jenkins

