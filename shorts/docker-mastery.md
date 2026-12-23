# Mastering Docker — From Zero to Production

## Hook
Docker changed the way we build, ship, and run software. In this lecture we will go from the basics all the way to multi-container apps — no prior experience needed. By the end you will understand containers, images, volumes, networking, and Docker Compose.

## The Problem: Works on My Machine
Every developer has heard it: the app works perfectly on the developer's laptop but fails in production. The reason is dependency drift — different OS versions, library versions, environment variables, and runtime configurations. Docker solves this by packaging the application and all its dependencies into a single portable unit called a container.
> Every developer has heard it: the app works on my machine but fails in production. The reason is dependency drift — different OS, library versions, and environment variables. Docker solves this by packaging the application and all its dependencies into a single portable unit called a container.

## What is a Container?
A container is a lightweight, isolated process that runs on top of the host operating system kernel. Unlike a virtual machine, which emulates an entire computer including its own OS, a container shares the host kernel and only packages the application code, runtime, libraries, and configuration it needs. This makes containers fast to start, small in size, and highly portable across any machine that runs Docker.
> A container is a lightweight isolated process sharing the host OS kernel. Unlike a virtual machine that emulates an entire computer, a container only packages the app code, runtime, and libraries it needs. This makes containers fast to start, small, and portable across any machine running Docker.

## Docker Architecture
Docker uses a client-server model. The Docker client sends commands to the Docker daemon, which does the heavy lifting of building, running, and managing containers. Images are stored locally or pulled from a registry such as Docker Hub. The key components are: the Docker Engine daemon, the client CLI, images which are read-only templates, containers which are running instances of images, and registries which store and distribute images.
> Docker uses a client-server model. The Docker client sends commands to the Docker daemon, which builds and runs containers. The key components are: the daemon, the CLI client, images as read-only templates, containers as running instances, and registries like Docker Hub that store and distribute images.

## Docker Images and Layers
A Docker image is a read-only template made of stacked layers. Each instruction in a Dockerfile creates a new layer. Layers are cached, so if you change only your application code, Docker only rebuilds the layers below the changed instruction — not the entire image. This layered approach makes builds fast and images small. You can think of each layer as a diff on top of the previous one.
> A Docker image is a read-only template built from stacked layers. Each Dockerfile instruction creates a new layer. Layers are cached — so if you only change your app code, Docker only rebuilds the layers that changed. This makes builds fast and images small. Think of each layer as a diff on top of the previous one.

## Writing Your First Dockerfile
A Dockerfile is a plain text recipe for building an image. The key instructions are: FROM sets the base image; RUN executes a shell command and commits the result as a new layer; COPY copies files from your host into the image; WORKDIR sets the working directory; EXPOSE declares which port the container listens on; and CMD defines the default command to run when the container starts. Keep images small by using slim or alpine base images and combining RUN commands to reduce layer count.
> A Dockerfile is a plain text recipe for building an image. FROM sets the base image. RUN executes shell commands. COPY copies files into the image. WORKDIR sets the working directory. EXPOSE declares the listening port. CMD sets the default startup command. Use slim or alpine base images and combine RUN commands to keep images small.

## Essential Docker Commands
The core commands you will use every day are: docker build to create an image from a Dockerfile; docker run to start a container from an image; docker ps to list running containers; docker stop and docker rm to stop and remove containers; docker images to list local images; docker pull and docker push to fetch and upload images from a registry; and docker logs to view a container's output. Add the dash dash rm flag to docker run to automatically clean up the container when it exits.
> The core daily commands are: docker build to create an image, docker run to start a container, docker ps to list running containers, docker stop and docker rm to clean up, docker images to list local images, docker pull and docker push for the registry, and docker logs to view output. Use the dash dash rm flag with docker run to auto-clean containers on exit.

## Volumes: Persistent Data
Containers are ephemeral — when a container is removed, all data written inside it is lost. Volumes solve this by mounting a directory from the host into the container. There are three types: named volumes managed by Docker, bind mounts that map a specific host path, and tmpfs mounts stored in memory. Use named volumes for databases and persistent app data, and bind mounts during development so code changes on your host appear instantly inside the container without rebuilding the image.
> Containers are ephemeral — when removed, all data inside is lost. Volumes solve this by mounting storage into the container. Named volumes are managed by Docker and are best for databases. Bind mounts map a specific host path and are ideal during development so code changes appear instantly inside the container without rebuilding the image.

## Networking: Containers Talking to Each Other
By default Docker creates a bridge network. Containers on the same network can reach each other by container name as the hostname. Use the dash p flag with docker run to publish a container port to the host — for example, dash p 8080 colon 80 maps host port 8080 to container port 80. For production multi-service apps, let Docker Compose create a named network automatically so services can find each other by their service name defined in the compose file.
> By default Docker creates a bridge network. Containers on the same network reach each other by container name. Use the dash p flag to publish a port to the host — for example, dash p 8080 colon 80 maps host port 8080 to container port 80. In Docker Compose, services automatically find each other by service name on a shared network.

## Docker Compose: Multi-Container Apps
Real applications are made of multiple services — a web server, a database, a cache. Docker Compose lets you define all of them in a single YAML file called docker-compose.yml. You declare each service with its image or build context, environment variables, port mappings, volumes, and dependencies. Then a single command, docker compose up, starts everything together. Docker compose down stops and removes all containers, networks, and volumes created by the compose file.
> Real apps have multiple services — web server, database, cache. Docker Compose lets you define all of them in a single YAML file. Declare each service with its image, ports, volumes, and dependencies. Then docker compose up starts everything together. Docker compose down stops and cleans up everything the file created.

## Docker Hub and Registries
Docker Hub is the default public registry where you can find thousands of official and community images. To use your own private images in production, you can push to Docker Hub under your username, or run a private registry inside your own infrastructure. Cloud providers offer managed registries: Amazon ECR, Google Artifact Registry, and Azure Container Registry. Tag your images with a version number before pushing so you can roll back to a previous version if needed.
> Docker Hub is the default public registry with thousands of official images. For private images, push to Docker Hub under your username, or use a managed registry from your cloud provider — Amazon ECR, Google Artifact Registry, or Azure Container Registry. Always tag images with a version number so you can roll back to a previous version if needed.

## Best Practices
Follow these best practices for production-ready Docker usage. Use official or verified base images. Never run containers as root — add a non-root user in your Dockerfile. Use multi-stage builds to keep final images small by separating the build environment from the runtime environment. Store secrets in environment variables or a secrets manager, never bake them into the image. Scan images for vulnerabilities with docker scout or Trivy. Set resource limits on containers to prevent runaway processes from consuming host resources.
> For production Docker: use official base images. Never run as root — add a non-root user. Use multi-stage builds to keep final images small. Store secrets in environment variables, never in the image. Scan images for vulnerabilities with docker scout or Trivy. Set CPU and memory limits on containers to prevent runaway processes.

## Call to Action
You now have a complete foundation in Docker — from understanding containers and images, to writing Dockerfiles, managing data with volumes, connecting services with networking, and orchestrating multi-container apps with Docker Compose. Practice by containerising one of your existing projects today. The best way to learn Docker is to use it.
> You now have a complete Docker foundation — containers, images, Dockerfiles, volumes, networking, and Compose. Practice by containerising one of your existing projects today. The best way to master Docker is to use it.
