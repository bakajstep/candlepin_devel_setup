# Candlepin Development Containers

This project provides a Docker-based development environment for Candlepin, as an alternative to the traditional Vagrant setup.

## 📁 Directory Layout

This project **must** be placed next to the Candlepin repository due to relative volume paths:

```
work/
├── candlepin
├── candlepin_devel_containers
```

Alternatively, you can manually update the volume mount in `docker-compose.yml` to point to your local Candlepin repository:

```yaml
volumes:
  - ../../candlepin:/candlepin
```

## 🚀 Starting the Development Environment

Navigate to the root of this repository and run:

```bash
podman compose -f ./cs9/docker-compose.yml up --build -d
```

This will build and start the containers in detached mode.

## 🔧 Running Candlepin

Once the containers are up and running, you need to connect to the Candlepin container and run the deploy script provided by the Candlepin repository.

### Default Setup (PostgreSQL)

The container is preconfigured to use the `postgres` service by default. You can start Candlepin using:

```bash
./bin/deployment/deploy -gaH
```

### Using MariaDB

To use MariaDB instead of PostgreSQL, set the `DBHOSTNAME` environment variable to `mariadb`:

```bash
DBHOSTNAME="mariadb" ./bin/deployment/deploy -gaHm
```

## 📌 Notes

- All commands should be run from the root of this repository unless otherwise noted.
- The Candlepin repository must reside in a directory named `candlepin`.

---

This setup replicates the original Vagrant-based environment with more flexibility via containerization.
