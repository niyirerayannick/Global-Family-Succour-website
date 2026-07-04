# Global Family Succour Organization (GFS) Website

Production-ready, fully dynamic NGO website for **Global Family Succour Organization** — a Christian non-profit dedicated to restoring families, empowering youth, and building strong communities.

## Stack

- **Django 5** with class-based views
- **Django templates** + **Tailwind CSS** (CDN)
- **HTMX** for dashboard interactivity
- **Alpine.js** for UI components (menus, modals, carousels)
- **CKEditor 5** for rich text
- **PostgreSQL-ready** (SQLite for local development)
- **Pillow** for images
- Custom **CMS dashboard** with role-based access

## Project structure

```
gfs_website/
├── config/           # Settings, URLs, WSGI/ASGI
├── apps/
│   ├── accounts/     # Users, roles, auth
│   ├── core/         # Site settings, legal pages, abstract models
│   ├── pages/        # Home, about, hero, impact, team, partners
│   ├── services/     # Services CRUD
│   ├── programs/     # Programs CRUD
│   ├── projects/     # Projects + gallery
│   ├── press/        # Events, publications, annual reports
│   ├── engagement/   # Forms: help, contact, volunteer, partner, member
│   ├── donations/    # Donation page, methods, records
│   └── dashboard/    # Custom CMS dashboard
├── templates/
├── static/
└── media/
```

## Quick start (local)

```bash
# 1. Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
copy .env.example .env   # Windows
# cp .env.example .env   # macOS / Linux

# 4. Run migrations and seed content
cd gfs_website
python manage.py migrate
python manage.py seed_gfs_content
python manage.py collectstatic --noinput

# 5. Start development server
python manage.py runserver
```

Visit:

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Public website |
| http://127.0.0.1:8000/dashboard/ | Custom CMS dashboard |
| http://127.0.0.1:8000/admin/ | Django admin (backup) |

**Default admin credentials** (change immediately in production):

- Username: `admin`
- Password: `admin123`

## Public pages

- Home, About Us, Services, Programs, Projects
- Press Room, Events, Research & Publications, Annual Reports
- Need Help, Jump In, Donate, Contact
- Privacy Policy, Terms and Conditions

All major content is editable from the dashboard without touching code.

## Dashboard roles

| Role | Access |
|------|--------|
| Super Admin | Full access |
| Content Manager | Pages, services, programs, projects, events, publications, gallery |
| Communication Officer | Press room, events, publications, gallery, testimonials |
| Support Officer | Help requests and contact messages |
| Donation Officer | Donation methods and records |
| Viewer | Read-only dashboard |

## Seed command

```bash
python manage.py seed_gfs_content
```

Seeds site settings, hero slide, vision/mission/values, services, programs, projects, legal pages, donation methods, impact stats, Jump In options, and the default admin user.

## Deploy on Coolify (SQLite)

Full guide: **[COOLIFY.md](COOLIFY.md)**

Quick checklist:

1. Create a Coolify **Application** from this repo (Dockerfile)
2. Set port **8000**
3. Add **persistent storage** mounted at `/data` (keeps SQLite + media)
4. Set environment variables:

```env
SECRET_KEY=your-long-random-secret
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
CSRF_TRUSTED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
DATA_DIR=/data
USE_POSTGRES=False
SECURE_SSL_REDIRECT=False
PORT=8000
```

5. Deploy, then log in at `/dashboard/` (`admin` / `admin123`) and change the password

## PostgreSQL (production)


Set in `.env`:

```
USE_POSTGRES=True
DB_NAME=gfs_db
DB_USER=gfs_user
DB_PASSWORD=strong-password
DB_HOST=localhost
DB_PORT=5432
DEBUG=False
SECRET_KEY=your-long-random-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

## Deployment (Ubuntu VPS + Nginx + Gunicorn)

### 1. System packages

```bash
sudo apt update
sudo apt install python3-venv python3-dev libpq-dev nginx postgresql postgresql-contrib
```

### 2. Database

```bash
sudo -u postgres createuser -P gfs_user
sudo -u postgres createdb -O gfs_user gfs_db
```

### 3. Application

```bash
cd /var/www
git clone <your-repo> gfs-website
cd gfs-website
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with production values
cd gfs_website
python manage.py migrate
python manage.py seed_gfs_content
python manage.py collectstatic --noinput
```

### 4. Gunicorn systemd service

`/etc/systemd/system/gfs.service`:

```ini
[Unit]
Description=GFS Gunicorn
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/gfs-website/gfs_website
EnvironmentFile=/var/www/gfs-website/.env
ExecStart=/var/www/gfs-website/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/run/gfs.sock \
    config.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now gfs
```

### 5. Nginx

`/etc/nginx/sites-available/gfs`:

```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    client_max_body_size 20M;

    location /static/ {
        alias /var/www/gfs-website/gfs_website/staticfiles/;
    }

    location /media/ {
        alias /var/www/gfs-website/gfs_website/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/gfs.sock;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/gfs /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 6. SSL (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

### 7. Backups

- Database: `pg_dump gfs_db > backup_$(date +%F).sql`
- Media: back up `gfs_website/media/` regularly
- Schedule with cron for daily backups

## Security notes

- Never commit `.env` or use the default `SECRET_KEY` in production
- Change the default admin password immediately
- Keep `DEBUG=False` in production
- CSRF protection is enabled by default
- Dashboard requires login; roles limit write access
- File uploads are validated (images and PDF/DOC for publications)
- Public forms include honeypot spam protection

## SEO

- Dynamic meta titles, descriptions, and Open Graph tags
- `sitemap.xml` and `robots.txt`
- Canonical URLs and Twitter card tags

## License

Proprietary — Global Family Succour Organization.
