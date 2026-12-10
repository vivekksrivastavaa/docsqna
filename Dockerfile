# ---- Build stage: JDK 21 ----
FROM eclipse-temurin:21-jdk AS build
WORKDIR /app
COPY gradlew settings.gradle build.gradle ./
COPY gradle gradle
RUN chmod +x gradlew && ./gradlew --no-daemon dependencies > /dev/null 2>&1 || true
COPY src src
RUN ./gradlew --no-daemon bootJar -x test

# ---- Runtime stage: JRE 21 ----
FROM eclipse-temurin:21-jre
WORKDIR /app
COPY --from=build /app/build/libs/*-SNAPSHOT.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]

# Build: docker build -t docsqanda-app .
# Run:   docker run -p 8080:8080 -e SPRING_AI_OPENAI_API_KEY=... -e SPRING_DATASOURCE_URL=jdbc:mariadb://host.docker.internal:3308/springai docsqanda-app


