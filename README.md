# Proxy Manager API

Backend service for managing and combining multiple VLESS subscription links into public subscription groups.

Proxy Manager allows users to store their subscription links, organize them into groups, and access the combined content through a single public URL.

## Features

- **User Authentication** — registration and login with JWT-based authentication using HTTP-only cookies.
- **Subscription Management** — add and retrieve VLESS subscription links.
- **Subscription Groups** — create groups and manage their associated subscriptions.
- **Public Subscription Links** — access combined subscription content without authentication using a unique public group ID.
- **Subscription Aggregation** — fetch and combine proxy configurations from multiple subscription sources.
- **Device Headers** — retrieve HTTP headers from the Happ client and temporarily store them in Redis.

## API Overview

Interactive API documentation is available through Swagger UI at `/docs`.

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate a user |

Authentication uses JWT tokens stored in cookies.

### Subscriptions

| Method | Endpoint | Description |
|---|---|---|
| POST | `/subscriptions/` | Add a subscription |
| GET | `/subscriptions/` | Get the user's subscriptions |
| GET | `/subscriptions/{sub_id}` | Get subscription details |

### Subscription Groups

| Method | Endpoint | Description |
|---|---|---|
| POST | `/sub_groups/` | Create a subscription group |
| GET | `/sub_groups/` | Get the user's groups |
| POST | `/sub_groups/{public_id}/subscriptions` | Add a subscription to a group |
| DELETE | `/sub_groups/{public_id}/subscriptions/{sub_id}` | Remove a subscription from a group |

### Public Links

| Method | Endpoint | Description |
|---|---|---|
| GET | `/links/{public_id}` | Get combined subscription content |

Public links do not require user authentication.

### Device Headers

| Method | Endpoint | Description |
|---|---|---|
| GET | `/headers/app` | Capture client headers |
| GET | `/headers/get` | Retrieve temporarily stored headers |

Headers captured from the Happ client are stored in Redis for 10 minutes.

## Configuration

Clone the repository:

```bash
git clone <repository-url>
cd proxy-manager-api
```

Create your environment file:

```bash
cp .env.example .env
```

Configure the required environment variables

Make sure to use the appropriate hostnames for your environment. When running through Docker Compose, the database and Redis services are accessible by their service names.

## Running with Docker Compose

Build and start the services:

```bash
docker compose up --build -d
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f api
```

Stop the services:

```bash
docker compose down
```

PostgreSQL and Redis data are stored in Docker volumes.

**Database setup:** The current application startup does not automatically create database tables. Database schema initialization or migrations must be performed before using the API.

## Development

The application uses asynchronous database operations and a shared asynchronous HTTP client.

Main components:

- **FastAPI dependencies** — provide database sessions, Redis connections, authentication and HTTPX client instances.
- **CRUD layer** — separates database operations from API routes.
- **SubsReader** — retrieves and combines subscription data from multiple sources.
- **Redis rate limiter** — uses an atomic Lua script to manage request counters.

## License

No license specified yet.