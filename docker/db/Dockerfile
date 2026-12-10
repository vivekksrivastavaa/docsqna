# MariaDB 11.7+ is required for native VECTOR support used by the Spring AI vector store
FROM mariadb:11.8

ENV MARIADB_ROOT_PASSWORD=root123 \
    MARIADB_DATABASE=springai

EXPOSE 3306

# The base image (mariadb:11.8) is pulled from Docker Hub automatically if not present locally.
# Easiest: docker compose up -d   (uses docker-compose.yml in the project root)
# Build: docker build -t docsqanda-db docker/db
# Run:   docker run -d --name docsqanda-db -p 3308:3306 -v docsqanda-data:/var/lib/mysql docsqanda-db

