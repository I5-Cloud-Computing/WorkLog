# WorkLog – Local Development Guide

## 1. Prerequisites

- Git
- Node.js 24
- npm
- Docker
- Docker Compose V2
- Visual Studio Code or another code editor

## 2. Clone the Repository

```bash
git clone https://github.com/I5-Cloud-Computing/WorkLog.git
cd WorkLog
git switch develop
git pull origin develop
```

## 3. Configure Node.js

If NVM is installed:

```bash
nvm install
nvm use
```

Verify the environment:

```bash
node -v
npm -v
docker --version
docker compose version
```

## 4. Configure Environment Variables

From the repository root:

```bash
cp .env.example .env
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
```

Each developer may use their own local database credentials.

The root and backend database credentials must match.

Never commit actual .env files.

## 5. Install Dependencies

```bash
cd frontend
npm ci

cd ../backend
npm ci

cd ..
```

## 6. Start PostgreSQL

```bash
docker compose up -d postgres
docker compose ps
```

PostgreSQL is available on localhost:5433.

Each developer uses an independent local database.

## 7. Run Database Migrations

```bash
cd backend
npm run migration:run
```

Database schema changes must use TypeORM migrations.

Do not enable automatic schema synchronization.

## 8. Start the Backend

From the backend directory:

```bash
npm run start:dev
```

Backend API:

http://localhost:3000/api

Swagger:

http://localhost:3000/api/docs

Health check:

http://localhost:3000/api/health

## 9. Start the Frontend

Open another terminal:

```bash
cd frontend
npm run dev
```

Frontend:

http://localhost:5173

## 10. Docker Backend Testing

Stop the locally running backend before starting
the Docker backend.

From the repository root:

```bash
docker compose --profile fullstack up -d --build
docker compose --profile fullstack ps
```

Verify:

```bash
curl -f http://localhost:3000/api/health
```

To return to normal development mode:

```bash
docker compose --profile fullstack stop backend
docker compose up -d postgres
```

Do not delete the PostgreSQL volume.

## 11. Code Quality Checks

Frontend:

```bash
cd frontend
npm run lint
npm run build
```

Backend:

```bash
cd backend
npm run lint
npm run test
npm run build
```

## 12. Git Workflow

The main branch is reserved for stable releases.

The develop branch is used for integration.

Create an individual feature branch:

```bash
git switch develop
git pull --ff-only origin develop
git switch -c feature/your-task
```

Implement and test the assigned feature.

Commit and push the changes:

```bash
git add .
git commit -m "feat: implement assigned feature"
git push -u origin feature/your-task
```

Create a pull request targeting develop.

All CI checks must pass before merging.

## 13. Development Rules

- Work only on assigned modules.
- Follow the agreed database design.
- Follow the agreed API contracts.
- Coordinate changes to shared files.
- Use TypeORM migrations for schema changes.
- Do not commit credentials.
- Commit package-lock.json when dependencies change.
- Test all changes before creating a pull request.
- Request peer review before merging.
- Do not push directly to main.

## 14. CI/CD

GitHub Actions automatically checks:

- Frontend dependencies
- Frontend lint and build
- Backend dependencies
- Backend lint and unit tests
- Backend production build
- Backend Docker image build

AWS continuous deployment will be configured
after the required cloud infrastructure is ready.

---

Prepared by Team 1 — WorkLog
