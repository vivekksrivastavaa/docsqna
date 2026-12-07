# MariaDB 11.7+ is required for native VECTOR support used by the Spring AI vector store
FROM mariadb:11.8

ENV MARIADB_ROOT_PASSWORD=root123 \
    MARIADB_DATABASE=springai

EXPOSE 3306

# Build: docker build -t docsqanda-db docker/db
# Run:   docker run -d --name docsqanda-db -p 3308:3306 -v docsqanda-data:/var/lib/mysql docsqanda-db

