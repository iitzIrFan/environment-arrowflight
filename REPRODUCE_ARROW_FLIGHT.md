Reproducing Arrow Flight Sanity Checks
=====================================

Prerequisites
- Docker & docker-compose installed and running
- Java 17+ (JDK) for Gradle tasks
- Git and network access to Maven Central

Overview
- This repository adds a small Arrow Flight test server under `environment_arrowflight/` and a Java sanity test in the Arrow Flight plugin: `plugin-jdbc-arrow-flight`.
- The test server is a minimal Python Arrow Flight server that serves a tiny table. The Java test uses the Arrow Flight Java client to read that table and assert row count.

Quick reproduction steps (local)

1. Start the Arrow Flight test server in Docker

```bash
cd environment_arrowflight
docker-compose build
docker-compose up -d
docker-compose ps
```

2. Run the Arrow Flight plugin tests (from the `plugin-jdbc` folder)

```bash
cd plugin-jdbc
./gradlew.bat :plugin-jdbc-arrow-flight:test
```

Notes
- The Java test uses Arrow Flight client libs and may require a matching `protobuf-java` runtime. The project `plugin-jdbc-arrow-flight/build.gradle` includes test dependencies for Arrow Flight and protobuf.
- The included Python server is a simple Flight server (non-Flight-SQL). The plugin `Query` task targets Arrow Flight SQL JDBC driver; running `Query` against a full Flight SQL server requires a Flight SQL implementation. The sanity test added here uses the Flight client to validate connectivity and streaming from the lightweight server.
- If the test is skipped due to missing protobuf runtime, ensure your build can download dependencies (network) or add the required `protobuf-java` artifact to your local Maven cache.

Files of interest
- `environment_arrowflight/` — Dockerfile, `flight_server.py`, `docker-compose.yml`, README
- `plugin-jdbc/plugin-jdbc-arrow-flight/build.gradle` — added test dependencies
- `plugin-jdbc/plugin-jdbc-arrow-flight/src/test/java/.../ArrowFlightSanityTest.java` — sanity test

Troubleshooting
- If Docker fails to build, check network access to PyPI (for `pyarrow`), or install `pyarrow` locally and rebase the image or vendor a prebuilt server image.
- If Gradle tests fail due to classpath issues, run with `--stacktrace` and confirm `protobuf-java` and Arrow artifacts are resolved in your `~/.gradle` cache.

Want me to: run full plugin test suite, or update the test to exercise the JDBC `Query` task (requires Flight SQL server)? Reply with preference.

Cammand to run the test directly:
Push-Location '<plugin-jdbc location on your machine>'; cmd /c "gradlew.bat :plugin-jdbc-arrow-flight:test --no-daemon --console=plain"; Pop-Location
