# To-Do App (Python / Flask) — CI/CD to AWS

A small, clean To-Do web app. Add a task, press Enter, and it appears in your list.
You can mark tasks done or delete them. Built to be shipped through a CI/CD pipeline:
GitHub → GitHub Actions → Docker image → Amazon ECR → EC2.

## Run it locally
```
pip install -r requirements.txt
python app.py
# open http://localhost:8000
```

## Run it with Docker
```
docker build -t todo-app .
docker run -d -p 8000:8000 todo-app
# open http://localhost:8000
```

## Ship it through the pipeline
1. Push this folder to a GitHub repo (use a PAT).
2. Create an ECR repository and add these GitHub Secrets:
   `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`, `ECR_REPOSITORY`.
3. Actions → Build and Deploy → Run workflow.
   The pipeline builds the image, pushes it to ECR, and the EC2 runner pulls and runs it.
4. Open `http://<EC2-PUBLIC-IP>:8000`.

## Routes
- `/` — the app (list + add form)
- `/add` — add a task (POST)
- `/toggle/<id>` — mark done / undone (POST)
- `/delete/<id>` — delete a task (POST)
- `/health` — health check, returns `{"status": "ok"}`

## Files
- `app.py` — Flask app (SQLite storage)
- `templates/index.html` — the page (styled)
- `requirements.txt` — Python packages
- `Dockerfile` — how the image is built
- `.github/workflows/deploy.yml` — the CI/CD pipeline
