# Deploy GFS on Coolify (SQLite)

This project is ready for Coolify using **Docker + SQLite**. Database and uploaded media are stored on a **persistent volume** so they survive redeploys.

## 1. Push the code

Push this repository to GitHub/GitLab/Bitbucket (or use a local Coolify source).

## 2. Create a Coolify application

1. Open Coolify → **New Resource** → **Application**
2. Connect your Git repository
3. Build pack: **Dockerfile** (auto-detected)
4. Port: **8000**

## 3. Persistent storage (required for SQLite)

Without a volume, the database is wiped on every deploy.

In Coolify → your app → **Persistent Storage** (or Volumes):

| Destination path | Purpose |
|------------------|---------|
| `/data` | SQLite database (`/data/db.sqlite3`) + media uploads (`/data/media/`) |

Create one volume mounted at `/data`.

## 4. Environment variables

In Coolify → **Environment Variables**, set:

```env
SECRET_KEY=generate-a-long-random-string-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
CSRF_TRUSTED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
DATA_DIR=/data
USE_POSTGRES=False
SECURE_SSL_REDIRECT=False
MAINTENANCE_MODE=False
PORT=8000
```

Optional email:

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your@email.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=info@globalfamilysuccour.org
ADMIN_EMAIL=info@globalfamilysuccour.org
```

Generate a secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## 5. Domain & SSL

1. Coolify → **Domains** → add `yourdomain.com`
2. Enable HTTPS (Coolify / Traefik / Caddy handles certificates)
3. Match `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` to that domain (include `https://`)

## 6. Deploy

Click **Deploy**. On first start the container will:

1. Run migrations
2. Collect static files
3. Seed GFS content and create admin user (only if the DB is empty)
4. Start Gunicorn

## 7. First login

Default admin (change immediately):

- URL: `https://yourdomain.com/dashboard/` or `/accounts/login/`
- Username: `admin`
- Password: `admin123`

Then go to **Dashboard → Site Settings** and update branding/contact info.

## Local Docker test (optional)

```bash
docker build -t gfs-website .
docker run --rm -p 8000:8000 \
  -e SECRET_KEY=dev-secret-key \
  -e DEBUG=False \
  -e ALLOWED_HOSTS=localhost,127.0.0.1 \
  -e CSRF_TRUSTED_ORIGINS=http://localhost:8000 \
  -e DATA_DIR=/data \
  -e USE_POSTGRES=False \
  -e SECURE_SSL_REDIRECT=False \
  -v gfs_data:/data \
  gfs-website
```

Open http://localhost:8000

## Backups

Back up the Coolify volume `/data` regularly:

- `db.sqlite3` — all content and form submissions
- `media/` — uploaded images and files

## Troubleshooting

| Issue | Fix |
|-------|-----|
| CSRF verification failed | Set `CSRF_TRUSTED_ORIGINS=https://your-exact-domain` |
| DisallowedHost | Add domain to `ALLOWED_HOSTS` |
| Data lost after deploy | Mount persistent volume at `/data` |
| Uploads missing | Same volume; confirm `DATA_DIR=/data` |
| 502 Bad Gateway | App port must be **8000** in Coolify |
| Static files 404 | Check deploy logs for `collectstatic` success |

## Notes

- Keep `USE_POSTGRES=False` for SQLite.
- Do not set `MAINTENANCE_MODE=True` unless you want the public site offline.
- For higher traffic later, you can switch to PostgreSQL by setting `USE_POSTGRES=True` and adding a Coolify Postgres service (no code change required beyond env vars).
