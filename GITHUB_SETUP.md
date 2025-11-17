# GitHub Setup and AWS Deployment Guide

This guide will help you set up your GitHub repository and configure automated deployment to AWS EC2.

## 📋 Prerequisites

1. **GitHub Account**
2. **AWS Account with EC2 instance running**
3. **Docker Hub Account** (optional, for container registry)

## 🚀 Step 1: Create GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository
2. Name it `django-ec2-learning` (or your preferred name)
3. Keep it public or private based on your preference
4. Don't initialize with README (we already have one)

## 📦 Step 2: Push Code to GitHub

```bash
# Navigate to project directory
cd django-ec2-learning

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Django EC2 deployment project"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/django-ec2-learning.git

# Push to GitHub
git push -u origin main
```

## 🔐 Step 3: Configure GitHub Secrets

Go to your GitHub repository → Settings → Secrets and variables → Actions

Add the following secrets:

### Required Secrets:

1. **EC2_HOST**
   - Your EC2 public IP or domain
   - Example: `54.123.456.789` or `your-domain.com`

2. **EC2_SSH_KEY**
   - Your EC2 private key content
   - Copy the entire content of your `.pem` file
   ```bash
   cat your-key.pem
   ```

### Optional Secrets (for Docker Hub):

3. **DOCKER_USERNAME**
   - Your Docker Hub username

4. **DOCKER_PASSWORD**
   - Your Docker Hub password or access token

5. **SLACK_WEBHOOK** (optional)
   - For deployment notifications

## 🖥️ Step 4: Prepare EC2 Instance

### SSH into your EC2 instance:

```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

### Install required software:

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu
newgrp docker

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Install Git
sudo apt install -y git

# Install PostgreSQL client (for database management)
sudo apt install -y postgresql-client

# Verify installations
docker --version
docker-compose --version
git --version
```

### Clone your repository on EC2:

```bash
cd /home/ubuntu
git clone https://github.com/YOUR_USERNAME/django-ec2-learning.git
cd django-ec2-learning
```

### Set up production environment:

```bash
# Copy and configure production environment
cp .env.example .env.prod

# Edit production environment variables
nano .env.prod
```

Update these critical values:
- `SECRET_KEY` - Generate a new one: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- `DEBUG=False`
- `ALLOWED_HOSTS` - Add your EC2 IP and domain
- Database credentials (if using RDS)
- Strong passwords for all services

## 🗄️ Step 5: Database Setup

### Option A: Use AWS RDS (Recommended)

1. Create RDS PostgreSQL instance in AWS Console
2. Configure security group to allow EC2 access
3. Update `DATABASE_HOST` in `.env.prod` with RDS endpoint

### Option B: Local PostgreSQL

```bash
# Install PostgreSQL
sudo apt install -y postgresql postgresql-contrib

# Create database and user
sudo -u postgres psql
CREATE DATABASE django_ec2_db;
CREATE USER django_user WITH PASSWORD 'your-strong-password';
GRANT ALL PRIVILEGES ON DATABASE django_ec2_db TO django_user;
\q

# Update .env.prod
DATABASE_HOST=localhost
```

## 🚦 Step 6: Test Manual Deployment

Before enabling automated deployment, test manually:

```bash
# On EC2
cd /home/ubuntu/django-ec2-learning

# Make deploy script executable
chmod +x scripts/deploy.sh

# Run deployment
./scripts/deploy.sh
```

## ✅ Step 7: Enable GitHub Actions

Once manual deployment works:

1. Push any change to the `main` branch
2. GitHub Actions will automatically:
   - Run tests
   - Build Docker images
   - Deploy to EC2

## 📊 Step 8: Monitor Deployments

### Check GitHub Actions:
- Go to Actions tab in your GitHub repository
- Monitor workflow runs

### Check EC2 logs:
```bash
# On EC2
docker-compose -f docker-compose.prod.yml logs -f
```

### Access your application:
- API: `http://your-ec2-ip`
- Admin: `http://your-ec2-ip/admin`
- Swagger: `http://your-ec2-ip/swagger`
- Flower: `http://your-ec2-ip:5555`

## 🔄 Workflow Overview

1. **Push to main branch** → Triggers GitHub Actions
2. **Run tests** → Ensures code quality
3. **Build Docker images** → Creates production containers
4. **Push to registry** → Stores images (optional)
5. **Deploy to EC2** → Updates production environment
6. **Run migrations** → Updates database schema
7. **Collect static** → Updates static files

## 🛠️ Troubleshooting

### GitHub Actions failing:

1. Check GitHub Secrets are correctly set
2. Verify EC2 security groups allow SSH from GitHub
3. Check Action logs for specific errors

### EC2 deployment issues:

```bash
# Check Docker status
docker ps
docker-compose -f docker-compose.prod.yml ps

# Check logs
docker-compose -f docker-compose.prod.yml logs web
docker-compose -f docker-compose.prod.yml logs nginx

# Restart services
docker-compose -f docker-compose.prod.yml restart
```

### Database connection issues:

```bash
# Test database connection
docker-compose -f docker-compose.prod.yml exec web python manage.py dbshell

# Check database logs
docker-compose -f docker-compose.prod.yml logs db
```

## 🔒 Security Best Practices

1. **Never commit secrets** - Use environment variables
2. **Rotate keys regularly** - Update EC2 keys and passwords
3. **Use HTTPS** - Set up SSL certificates with Let's Encrypt
4. **Limit SSH access** - Configure security groups properly
5. **Regular updates** - Keep system and dependencies updated

## 📝 Next Steps

1. **Set up domain name** - Point domain to EC2 IP
2. **Configure SSL** - Use Certbot for HTTPS
3. **Set up monitoring** - CloudWatch, New Relic, or Datadog
4. **Configure backups** - Automated database backups
5. **Set up CDN** - CloudFront for static files

## 🆘 Support

- Check GitHub Actions logs for deployment issues
- Review EC2 system logs: `journalctl -xe`
- Docker logs: `docker-compose logs`
- Django logs: Check `debug.log` in project directory

---

Happy Deploying! 🚀