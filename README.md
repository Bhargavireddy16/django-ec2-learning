# Django EC2 Learning Project

A production-ready Django REST API backend designed for AWS EC2 deployment learning. This project demonstrates enterprise-level architecture patterns with Docker, PostgreSQL, Nginx, Redis, and Celery.

## Features

- 🚀 Production-ready Django REST API
- 🐳 Docker multi-container orchestration
- 🗄️ PostgreSQL database with migrations
- 🔄 Nginx reverse proxy
- 📦 Poetry dependency management
- ⚡ Celery for async tasks with Redis
- 🔒 Production-grade security settings
- ☁️ AWS EC2 deployment ready
- 🎯 Environment-based configuration
- 📚 Swagger API documentation

## Project Structure

```
django-ec2-learning/
├── apps/                    # Django applications
│   ├── common/             # Shared utilities
│   ├── users/              # User management
│   └── items/              # Sample resource
├── backend_config/         # Project configuration
├── scripts/                # Deployment scripts
├── docker-compose.yml      # Development orchestration
├── docker-compose.prod.yml # Production orchestration
└── Dockerfile              # Multi-stage Docker build
```

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.10+
- Poetry (optional for local development)

### Local Development Setup

1. **Clone the repository:**
```bash
git clone <repository-url>
cd django-ec2-learning
```

2. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. **Start the services:**
```bash
docker-compose up -d
```

4. **Run migrations:**
```bash
docker-compose exec web python manage.py migrate
```

5. **Create a superuser:**
```bash
docker-compose exec web python manage.py createsuperuser
```

6. **Access the application:**
- API: http://localhost:8000
- Admin: http://localhost:8000/admin
- Swagger: http://localhost:8000/swagger
- Flower (Celery monitoring): http://localhost:5555

## API Endpoints

### Users
- `GET /api/v1/users/` - List users
- `POST /api/v1/users/` - Create user
- `GET /api/v1/users/{id}/` - Get user details
- `GET /api/v1/users/me/` - Get current user

### Items
- `GET /api/v1/items/` - List items
- `POST /api/v1/items/` - Create item
- `GET /api/v1/items/{id}/` - Get item details
- `POST /api/v1/items/{id}/process/` - Trigger async processing

## AWS EC2 Deployment

### 1. Launch EC2 Instance

- Ubuntu 22.04 LTS
- t3.medium (minimum)
- 30GB storage
- Security Groups:
  - SSH (22) from your IP
  - HTTP (80) from anywhere
  - HTTPS (443) from anywhere

### 2. Connect and Setup

```bash
ssh -i your-key.pem ubuntu@your-ec2-ip

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

### 3. Deploy Application

```bash
# Clone project
git clone <repository-url>
cd django-ec2-learning

# Setup production environment
cp .env.example .env.prod
# Edit .env.prod with production values

# Deploy
chmod +x scripts/deploy.sh
./scripts/deploy.sh
```

## Database Options

### Option A: AWS RDS (Recommended)
- Create RDS PostgreSQL instance
- Update DATABASE_HOST in .env.prod

### Option B: Local PostgreSQL
```bash
sudo apt install -y postgresql postgresql-contrib
# Setup database as per documentation
```

## Environment Variables

Key environment variables:

- `SECRET_KEY` - Django secret key (generate a strong one)
- `DEBUG` - Set to False in production
- `ALLOWED_HOSTS` - Your domain/IP addresses
- `DATABASE_*` - Database configuration
- `CELERY_BROKER_URL` - Redis connection
- `AWS_*` - S3 configuration (optional)

## Docker Commands

```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild images
docker-compose build

# Execute commands in container
docker-compose exec web python manage.py <command>
```

## Testing

```bash
# Run tests
docker-compose exec web python manage.py test

# Check code formatting
docker-compose exec web black . --check
docker-compose exec web ruff .
```

## Monitoring

- **Flower**: http://localhost:5555 - Celery task monitoring
- **Logs**: `docker-compose logs -f`
- **Health Check**: http://localhost:8000/health/

## Security Considerations

- Change all default passwords
- Generate new SECRET_KEY for production
- Keep DEBUG=False in production
- Configure HTTPS with SSL certificates
- Regular security updates
- Use environment variables for secrets

## Troubleshooting

### Database Connection Issues
```bash
docker-compose logs db
# Check credentials in .env
```

### Static Files Not Loading
```bash
docker-compose exec web python manage.py collectstatic --noinput
```

### Celery Tasks Not Running
```bash
docker-compose logs celery-worker
# Check Redis connection
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.

---

Built with ❤️ for learning AWS EC2 deployment with Django
