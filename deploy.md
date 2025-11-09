# Deployment Guide

## Vercel Deployment Steps

1. **Install Vercel CLI:**
```bash
npm i -g vercel
```

2. **Login to Vercel:**
```bash
vercel login
```

3. **Set Environment Variables in Vercel:**
```bash
vercel env add DATABASE_URL
# Enter: libsql://area-jeevith.aws-ap-south-1.turso.io

vercel env add TURSO_AUTH_TOKEN
# Enter your token from .env file
```

4. **Deploy:**
```bash
vercel --prod
```

## Environment Variables Required:
- `DATABASE_URL`: libsql://area-jeevith.aws-ap-south-1.turso.io
- `TURSO_AUTH_TOKEN`: Your Turso authentication token

## API Endpoints:
- Base URL: https://ourarea.vercel.app
- Docs: https://ourarea.vercel.app/docs
- Health: https://ourarea.vercel.app/