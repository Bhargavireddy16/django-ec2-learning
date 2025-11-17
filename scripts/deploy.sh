#!/bin/bash
# deploy.sh - Automated deployment script for EC2

set -e

echo "========================================="
echo "Starting deployment process..."
echo "========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if running on EC2
if [ ! -f /etc/ec2-metadata ]; then
    echo -e "${YELLOW}Warning: Not running on EC2 instance${NC}"
fi

# Navigate to project directory
cd /home/ubuntu/django-ec2-learning || exit 1

# Pull latest code from git (if using git)
if [ -d .git ]; then
    echo -e "${GREEN}Pulling latest code from git...${NC}"
    git pull origin main
fi

# Load environment variables
if [ -f .env.prod ]; then
    export $(cat .env.prod | grep -v '^#' | xargs)
fi

# Stop existing containers
echo -e "${GREEN}Stopping existing containers...${NC}"
docker-compose -f docker-compose.prod.yml down

# Build new images
echo -e "${GREEN}Building Docker images...${NC}"
docker-compose -f docker-compose.prod.yml build

# Start containers
echo -e "${GREEN}Starting containers...${NC}"
docker-compose -f docker-compose.prod.yml up -d

# Wait for services to be ready
echo -e "${YELLOW}Waiting for services to initialize...${NC}"
sleep 30

# Run migrations
echo -e "${GREEN}Running database migrations...${NC}"
docker-compose -f docker-compose.prod.yml exec -T web python manage.py migrate

# Collect static files
echo -e "${GREEN}Collecting static files...${NC}"
docker-compose -f docker-compose.prod.yml exec -T web python manage.py collectstatic --noinput

# Create superuser if it doesn't exist
echo -e "${GREEN}Checking for superuser...${NC}"
docker-compose -f docker-compose.prod.yml exec -T web python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(email='admin@example.com').exists():
    User.objects.create_superuser('admin@example.com', 'admin', 'changeme123')
    print('Superuser created')
else:
    print('Superuser already exists')
"

# Show container status
echo -e "${GREEN}Deployment complete! Container status:${NC}"
docker-compose -f docker-compose.prod.yml ps

# Show logs
echo -e "${YELLOW}Recent logs:${NC}"
docker-compose -f docker-compose.prod.yml logs --tail=20

echo "========================================="
echo -e "${GREEN}Deployment successful!${NC}"
echo "Access your application at: http://your-ec2-ip"
echo "Admin panel: http://your-ec2-ip/admin"
echo "API docs: http://your-ec2-ip/swagger"
echo "========================================="