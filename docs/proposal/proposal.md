
# WorkLog – Project Proposal and Architecture Design

**Team:** Team 1  
**Project:** WorkLog – Enterprise Employee Time Tracking System  
**Course:** Introduction to Cloud Computing  
**Institution:** Institute of Technology of Cambodia  
**Academic Year:** 2026–2027  
**Date:** 23 December 2026  
**Cloud Provider:** Amazon Web Services (AWS)  
**Repository:** https://github.com/I5-Cloud-Computing/WorkLog


## 1. Problem Statement and Target Users

### 1.1 Problem Statement

Many organizations still use spreadsheets or manual records
to manage employee working hours, projects, and daily tasks.

These methods can cause inaccurate time records, difficulty
monitoring employee productivity, and delays in identifying
employees who have not completed their required working hours.

WorkLog is a cloud-native employee time tracking system
inspired by Clockify. It provides a centralized platform
for recording working hours, managing projects and tasks,
monitoring employee compliance, and generating reports.

The system uses AWS cloud services to support scalability,
availability, security, and automated background processing.

### 1.2 Target Users

| Role | Responsibility |
|---|---|
| Employee | Record working hours, manage assigned tasks, and view personal timesheets |
| Manager | Manage projects, assign tasks, monitor employee working hours, and view team reports |
| Administrator | Manage users, departments, roles, working-hour policies, and system settings |

### 1.3 Project Objectives

- Digitize employee working-hour records.
- Automate daily and weekly working-hour validation.
- Provide visibility into employee working hours.
- Simplify project and task management.
- Reduce manual administrative work.
- Support secure and scalable cloud-native deployment.
- Demonstrate practical AWS cloud architecture.


## 2. Features and Project Scope

### 2.1 Minimum Viable Product (MVP)

The following features are planned for the initial
demonstrable version of WorkLog.

| Feature | Description |
|---|---|
| Authentication | Secure login, logout, password recovery, and role-based access |
| User Management | Manage employees, managers, and administrators |
| Project Management | Create and manage projects |
| Task Management | Create tasks and assign them to employees |
| Time Tracking | Start and stop timers or submit manual time entries |
| Timesheet | View daily and weekly working hours |
| Rule Engine | Calculate and validate required working hours |
| Dashboard | Display personal and team working-hour summaries |
| Notification | Remind employees about incomplete working hours |

### 2.2 Business Rules

WorkLog supports configurable working-hour policies.

The initial proposed company policy is:

| Period | Daily Requirement | Weekly Target |
|---|---:|---:|
| Week 1 | 8 hours per working day | 48 hours |
| Week 2 | 8 hours per working day | 48 hours |
| Week 3 | 8 hours per working day | 40 hours |
| Week 4 | 8 hours per working day | 40 hours |

Additional rules:

- Employees can record time on assigned tasks only.
- Working durations must not be negative.
- Inactive employees are excluded from compliance checks.
- Employees are checked only on scheduled working days.
- Working-hour targets can be configured by administrators.
- Employees receive reminders when their daily target is not met.

These working-hour policies are proposed examples and
may be adjusted according to organizational requirements.

A 48-hour weekly target may correspond to six
8-hour working days, while a 40-hour weekly target
may correspond to five 8-hour working days.

Holiday, leave, overtime, and additional calendar-week
policies will be finalized during implementation.

### 2.3 Non-Functional Requirements

| Requirement | Description |
|---|---|
| Scalability | Support increasing numbers of users and requests |
| Availability | Distribute backend workloads across two Availability Zones |
| Security | Protect user accounts, employee information, and application resources |
| Performance | Provide responsive application interfaces and APIs |
| Reliability | Support retry mechanisms and failure handling |
| Maintainability | Use modular application components and documented APIs |
| Observability | Provide centralized application logs and monitoring |
| Cost Efficiency | Monitor resource usage and optimize cloud expenses |

### 2.4 Stretch Goals

The following features may be implemented after the
core application is completed:

- Advanced reporting and analytics.
- PDF and CSV report exports.
- Automated weekly compliance checks.
- Advanced notification preferences.
- Project productivity analysis.
- Automated CI/CD deployment.
- Performance and load testing.


## 3. System Architecture

### Architecture Share Link

[Explore the architecture in Archboard](https://archboard.rathpisey.site/share/SnsGeNU2RM3QX-kclMcHIg)

### Architecture Diagram

![Architecture diagram](../architecture/architecture.svg)

*Figure 1: Proposed WorkLog AWS cloud architecture.*

### 3.1 Architecture Overview

WorkLog uses a cloud-native architecture that combines
containerized backend services with managed AWS services.

The high-level architecture diagram consists of
15 blocks, 20 connections, and 7 zones.

Amazon CloudFront delivers the frontend application
stored in Amazon S3.

Amazon Cognito provides authentication and identity
management for employees, managers, and administrators.

An Application Load Balancer distributes incoming API
requests between two Amazon ECS Fargate backend tasks
running in separate Availability Zones.

Amazon Aurora PostgreSQL stores the main relational
application records, including users, projects, tasks,
and time entries.

Amazon DynamoDB stores daily working-hour projections
and compliance results.

Amazon EventBridge Scheduler triggers AWS Lambda
daily at 17:15 Cambodia time to perform employee
working-hour compliance checks.

Amazon SNS publishes employee reminder notifications,
while Amazon SQS provides a dead-letter queue for
failed scheduled event deliveries.

Amazon CloudWatch collects application logs and
execution metrics.

### 3.2 Proposed Technology Stack

WorkLog uses a modern technology stack designed for
scalability, security, maintainability, and cloud-native
deployment on AWS.

#### 3.2.1 Frontend

| Technology | Purpose |
|---|---|
| React | Build interactive and reusable user interfaces |
| TypeScript | Provide type safety and improve code maintainability |
| Vite | Frontend development and build tooling |
| Tailwind CSS | Responsive and consistent user interface styling |
| React Router | Client-side navigation |
| Axios | Communication with backend REST APIs |

The frontend will provide responsive interfaces for
employees, managers, and administrators.

#### 3.2.2 Backend

| Technology | Purpose |
|---|---|
| Node.js | Backend JavaScript runtime environment |
| NestJS | Modular and scalable backend framework |
| TypeScript | Backend application development |
| TypeORM | Database entity mapping, relationships, queries, and migrations |
| REST API | Communication between frontend and backend |
| Swagger / OpenAPI | API documentation and testing |
| class-validator | Request data validation |
| class-transformer | Transform request data into application objects |

The backend will use NestJS with TypeORM to manage
application entities, database relationships,
transactions, and schema migrations.

Database schema changes will be managed through
TypeORM migrations rather than automatic schema
synchronization in production.

#### 3.2.3 Database

| Technology | Purpose |
|---|---|
| PostgreSQL | Relational database engine |
| Amazon Aurora Serverless v2 | Managed PostgreSQL-compatible database |
| Amazon DynamoDB | Daily working-hour projections and compliance results |

Aurora PostgreSQL serves as the authoritative source
for users, projects, tasks, and time entries.

TypeORM provides the database access layer between
the NestJS backend and Aurora PostgreSQL.

DynamoDB supports daily compliance data processing.

#### 3.2.4 Authentication and Security

| Technology | Purpose |
|---|---|
| Amazon Cognito | User authentication and identity management |
| JWT | Token-based API authentication |
| RBAC | Role-based access control |
| AWS IAM | AWS resource access management |
| AWS Secrets Manager | Secure storage of credentials |
| HTTPS / TLS | Encrypted network communication |
| Security Groups | Network-level access control |

The backend will validate authentication tokens and
enforce access permissions according to user roles.

#### 3.2.5 Cloud Infrastructure and Deployment

| Technology | Purpose |
|---|---|
| Docker | Package backend applications into containers |
| Amazon ECR | Store Docker container images |
| Amazon ECS Fargate | Run backend containers |
| Application Load Balancer | Distribute backend API requests |
| Amazon VPC | Isolated cloud networking |
| Regional NAT Gateway | Outbound connectivity for private backend containers |
| Amazon S3 | Store frontend files and generated reports |
| Amazon CloudFront | Frontend content delivery and API routing |
| Amazon CloudWatch | Centralized logging and monitoring |

#### 3.2.6 Testing and Quality Assurance

| Technology | Purpose |
|---|---|
| Jest | Backend unit and integration testing |
| Supertest | REST API integration testing |
| Postman | Manual API testing |
| ESLint | JavaScript and TypeScript code quality |
| Prettier | Consistent source code formatting |
| Apache JMeter | Optional performance and load testing |

#### 3.2.7 Development and Collaboration Tools

| Technology | Purpose |
|---|---|
| Git | Source code version control |
| GitHub | Repository hosting and team collaboration |
| GitHub Actions | Proposed automated testing and CI/CD |
| Visual Studio Code | Application development |
| Figma | User interface and user experience design |
| Archboard | Cloud architecture design |
| AWS Pricing Calculator | Cloud infrastructure cost estimation |
| Markdown | Technical documentation |

The technology stack separates frontend, backend,
database, and cloud infrastructure responsibilities.

This separation allows team members to develop,
test, and maintain individual components independently.

TypeORM is selected as the backend ORM.
Other proposed development tools will be confirmed
by the team before full application implementation.

### 3.3 Network Design

The application is designed to run within a Virtual
Private Cloud across two Availability Zones.

**AWS Region:** US East (N. Virginia)

| Network Component | Name | Proposed CIDR |
|---|---|---|
| VPC | team1-vpc | 10.0.0.0/16 |
| Public Subnet A | team1-public-a | 10.0.1.0/24 |
| Public Subnet B | team1-public-b | 10.0.2.0/24 |
| Private Subnet A | team1-app-a | 10.0.11.0/24 |
| Private Subnet B | team1-app-b | 10.0.12.0/24 |

Availability Zones:

- us-east-1a
- us-east-1b

The internet-facing Application Load Balancer uses
both public subnets.

The ECS backend tasks run in private subnets and
are not directly accessible from the public internet.

Aurora uses a private database subnet group spanning
both Availability Zones.

The proposed deployment includes one Regional NAT
Gateway operating across two Availability Zones
to provide outbound connectivity for private
backend containers.

Regional AWS services such as S3, DynamoDB, Lambda,
EventBridge, SNS, SQS, and CloudWatch are represented
outside the VPC.

Private backend tasks will access required AWS
services through appropriate network routes.

VPC endpoints may be considered during implementation
to improve network security and optimize costs.

### 3.4 User Action Through the Architecture

**Scenario: An employee submits a time entry.**

1. The employee accesses WorkLog through CloudFront.
2. CloudFront retrieves frontend files from Amazon S3.
3. The employee signs in through Amazon Cognito.
4. Cognito provides authentication tokens.
5. The employee selects an assigned task and submits
   a time entry.
6. The frontend sends an authenticated HTTPS API request.
7. CloudFront forwards the API request to the
   Application Load Balancer.
8. The load balancer forwards the request to a healthy
   ECS backend task in either Availability Zone.
9. The backend validates the authentication token,
   employee permissions, and submitted working duration.
10. The NestJS backend uses TypeORM to store the time
    entry in Aurora PostgreSQL.
11. The daily working-hour projection is updated in DynamoDB.
12. The backend returns the result to the frontend.
13. The employee's timesheet displays the updated working hours.

Aurora PostgreSQL is the authoritative source of
application records.

DynamoDB contains a projection used for daily
compliance processing.

A reliable synchronization mechanism will be implemented
to maintain consistency between the two databases.

### 3.5 High Availability

The architecture distributes backend tasks across
two Availability Zones.

If one backend task or Availability Zone becomes
unavailable, the Application Load Balancer can route
requests to healthy tasks in the remaining zone.

Aurora is planned to use a multi-AZ cluster design
with a writer and a reader instance to support
database availability and failover.

The actual database capacity and cost of the writer
and reader configuration must be validated before
deployment.

The Regional NAT Gateway is planned to operate
across both Availability Zones.

CloudFront, S3, DynamoDB, and Lambda provide managed
service capabilities that reduce infrastructure
management requirements.

The proposed architecture supports high availability,
but actual failover behavior and application
availability must be validated during deployment.

### 3.6 Scalability

WorkLog is designed to support increasing numbers
of employees and application requests.

The proposed scaling mechanisms include:

- ECS Service Auto Scaling for backend tasks.
- Application Load Balancer for traffic distribution.
- Aurora Serverless v2 for adjustable database capacity.
- DynamoDB on-demand capacity for variable workloads.
- AWS Lambda for background processing.
- CloudFront caching for frontend content delivery.

The initial cost estimate assumes a small academic
deployment rather than a full enterprise workload.


## 4. AWS Services and Justification

| AWS Service | Justification |
|---|---|
| Amazon VPC | Provides an isolated network for application resources |
| Application Load Balancer | Distributes requests between healthy backend tasks |
| Amazon ECS Fargate | Runs containerized APIs without managing EC2 servers |
| Amazon Aurora PostgreSQL | Supports relational data, transactions, and database availability |
| Amazon DynamoDB | Supports scalable daily compliance data access |
| Amazon S3 | Stores frontend files and generated reports |
| Amazon CloudFront | Delivers frontend content efficiently through edge locations |
| Amazon Cognito | Provides secure user authentication and identity management |
| AWS Lambda | Executes automated background functions without continuously running servers |
| Amazon EventBridge Scheduler | Automatically triggers scheduled working-hour checks |
| Amazon SNS | Publishes employee reminder notifications |
| Amazon SQS | Stores failed scheduled event deliveries for investigation |
| Amazon CloudWatch | Provides centralized logs, metrics, and monitoring |
| AWS Secrets Manager | Securely stores database credentials and sensitive configuration |
| Amazon ECR | Stores Docker images used by ECS Fargate |

### 4.1 Supporting Infrastructure Services

The deployment plan includes supporting infrastructure
that is not explicitly represented as separate blocks
in the high-level architecture diagram.

**Amazon Elastic Container Registry (ECR)**

Amazon ECR stores Docker container images used
to deploy and update the ECS Fargate backend.

**AWS Secrets Manager**

AWS Secrets Manager securely stores database
credentials and sensitive application configuration.

**Regional NAT Gateway**

One Regional NAT Gateway operating across two
Availability Zones provides outbound connectivity
for private backend containers.

**AWS Identity and Access Management (IAM)**

AWS IAM manages permissions between application
components and AWS services.

These supporting resources are included where
applicable in the AWS cost estimation.

### 4.2 Security Design

The implementation will apply the following controls:

- Amazon Cognito for user authentication.
- Backend validation of authentication tokens.
- Role-based authorization in the backend.
- HTTPS for client communication.
- Restricted access to the S3 frontend origin.
- Private subnets for backend tasks and databases.
- Security groups to restrict network access.
- AWS IAM roles with least-privilege permissions.
- AWS Secrets Manager for sensitive configuration.
- Encryption for stored and transmitted data.
- Restricted access to employee working-hour records.
- Employee-specific notification delivery.
- Validation of user input and API requests.

The API origin will be configured to prevent
unauthorized access that bypasses CloudFront.

Sensitive information will not be hardcoded in
source code or committed to the GitHub repository.

### 4.3 Monitoring and Reliability

Amazon CloudWatch will collect backend and Lambda
execution logs.

The team will configure monitoring for:

- Backend application errors.
- ECS task health.
- API response performance.
- Lambda execution failures.
- Notification delivery failures.
- Database resource utilization.

Retry mechanisms, idempotent processing, and
dead-letter queues will be used where appropriate
to improve system reliability.


## 5. Monthly Cost Estimation

The AWS cost estimation is based on a small academic
deployment with approximately 100 registered users,
50 daily active users, and 100,000 monthly API requests.

**AWS Region:** US East (N. Virginia)

**Estimated Monthly Cost:** $208.82

**Pricing Calculator Share Link:**

[View the WorkLog AWS Pricing Estimate](https://calculator.aws/#/estimate?id=ba65dcb66d93ac31690fcf0fa81850a9a1ff59ed)

### Cost Estimation Evidence – Page 1

![AWS Cost Estimation Page 1](images/01-cost-estimate.png)

*Figure 2: AWS Pricing Calculator summary and service costs, page 1.*

### Cost Estimation Evidence – Page 2

![AWS Cost Estimation Page 2](images/02-cost-estimate.png)

*Figure 3: AWS Pricing Calculator summary and remaining service costs, page 2.*

The estimate assumes applicable AWS free usage allowances.

Actual costs may vary depending on resource utilization,
network traffic, database capacity, and AWS pricing changes.


## 6. Team Responsibilities

WorkLog is developed collaboratively by five members.

| Member | Proposed Responsibility | Main Deliverables |
|---|---|---|
| Davin Vatanak | Backend Development | API development and business logic |
| Din Rasy | Infrastructure | AWS architecture, networking, and deployment |
| Chheang Kakda | Frontend Development | User interface and API integration |
| Huy Chanchhinghoir | Backend Development | Database, time tracking, and rule validation |
| Chork Ratanakdavid | Team Leader, Quality and Documentation | Coordination, testing, documentation, and submission |

The responsibilities are provisional and may be
adjusted based on the team's final agreement.

### 6.1 Development Workflow

The team uses GitHub for version control and
collaborative development.

| Branch | Purpose |
|---|---|
| main | Default branch and stable milestone releases |
| develop | Integration of completed development work |
| feature/* | Individual feature development |
| fix/* | Bug fixes |
| docs/* | Project documentation |
| proposal | Task 1 proposal and architecture submission |

All completed contributions are submitted through
pull requests and reviewed by another team member.

Regular development work is merged into `develop`.

Stable and reviewed milestone releases are merged
into `main`.

For this milestone, the proposal branch will be merged
into the default branch after peer review,
as required by the instructor.

### 6.2 Collaboration Guidelines

- Create a separate branch for assigned tasks.
- Use meaningful commit messages.
- Avoid committing credentials and sensitive information.
- Test changes before creating a pull request.
- Request review from another team member.
- Resolve merge conflicts before integration.
- Keep the default branch stable.
- Update documentation when architecture or requirements change.


## 7. Risks and Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| AWS cost exceeds budget | High | Configure budget alerts and monitor resource usage |
| Availability Zone failure | High | Distribute backend tasks across two Availability Zones |
| Unauthorized access | High | Apply Cognito authentication, IAM, and role-based authorization |
| Database inconsistency | High | Define authoritative records and reliable data synchronization |
| Duplicate Lambda events | Medium | Use deterministic identifiers and idempotent processing |
| Notification delivery failure | Medium | Configure retries and failure-handling mechanisms |
| Data loss | High | Configure database backups and recovery procedures |
| Integration delays | Medium | Define API contracts and test components incrementally |
| Team development conflicts | Medium | Use feature branches and reviewed pull requests |
| Limited project time | High | Prioritize the minimum viable product before stretch goals |
| Resource capacity limitations | Medium | Monitor performance and adjust resource allocation |

The team will review these risks throughout the
development and deployment process.


## 8. Next Milestone Plan

The next development milestone will focus on
establishing the application foundation and
implementing core features.

| Task | Expected Deliverable |
|---|---|
| Finalize Technology Stack | Agreed frontend and backend technologies |
| Database Design | ERD, schema, and data relationships |
| Backend Setup | NestJS application and REST API structure |
| Database Integration | TypeORM entities, relationships, and migrations |
| Frontend Setup | React application and shared UI components |
| Authentication | Cognito integration and role-based access |
| Project Management | Project and task management APIs |
| Time Tracking | Timer and manual time-entry functionality |
| Timesheet | Daily and weekly working-hour calculations |
| AWS Infrastructure | VPC, subnets, ECS, and database configuration |
| Containerization | Docker configuration and ECR repository |
| Testing | Unit tests and integration tests |
| Documentation | Updated technical documentation |

Development will be completed incrementally using
GitHub pull requests and peer review.


## 9. Repository Structure

```text
WorkLog/
├── README.md
├── .gitignore
│
├── docs/
│   ├── architecture/
│   │   └── architecture.svg
│   │
│   ├── lambda/
│   │   ├── images/
│   │   │   ├── daily-hours-architecture.png
│   │   │   ├── daily-hours-workflow.png
│   │   │   └── lambda-test-result.png
│   │   └── lambda-plan.md
│   │
│   └── proposal/
│       ├── images/
│       │   ├── 01-cost-estimate.png
│       │   └── 02-cost-estimate.png
│       └── proposal.md
│
└── lambda/
    └── check-daily-hours/
        ├── expected_output.json
        ├── lambda_function.py
        └── test_event.json
```

### 9.1 Current Milestone Deliverables

| File | Description |
|---|---|
| `docs/proposal/proposal.md` | Project proposal and architecture design report |
| `docs/architecture/architecture.svg` | Exported Archboard architecture diagram |
| `docs/proposal/images/01-cost-estimate.png` | AWS pricing summary and service costs, page 1 |
| `docs/proposal/images/02-cost-estimate.png` | AWS pricing summary and service costs, page 2 |


## 10. Conclusion

WorkLog is a proposed cloud-native employee time
tracking system designed to improve working-hour
management, project coordination, and employee
compliance monitoring.

The proposed technology stack uses React and TypeScript
for frontend development, NestJS and Node.js for
backend development, TypeORM for database access,
and Aurora PostgreSQL and DynamoDB for data storage.

The proposed architecture distributes containerized
backend services across two Availability Zones
and uses managed AWS services to support scalability,
security, availability, and efficient resource utilization.

The AWS Pricing Calculator estimates a monthly
infrastructure cost of $208.82 for the proposed
academic workload.

The project proposal, architecture design, and cost
estimation provide a foundation for the next
implementation milestone.

The team will continue developing WorkLog through
incremental implementation, testing, documentation,
and collaborative GitHub workflows.


## References

- [WorkLog GitHub Repository](https://github.com/I5-Cloud-Computing/WorkLog)
- [WorkLog Architecture – Archboard](https://archboard.rathpisey.site/share/SnsGeNU2RM3QX-kclMcHIg)
- [WorkLog AWS Pricing Estimate](https://calculator.aws/#/estimate?id=ba65dcb66d93ac31690fcf0fa81850a9a1ff59ed)
- [AWS Documentation](https://docs.aws.amazon.com/)
- [AWS Pricing Calculator](https://calculator.aws/)
- [NestJS Documentation](https://docs.nestjs.com/)
- [React Documentation](https://react.dev/)
- [TypeORM Documentation](https://typeorm.io/)
- [TypeScript Documentation](https://www.typescriptlang.org/docs/)
- [Docker Documentation](https://docs.docker.com/)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Clockify](https://clockify.me/)


**Prepared by Team 1**  
Introduction to Cloud Computing  
Institute of Technology of Cambodia  
Academic Year 2026–2027
