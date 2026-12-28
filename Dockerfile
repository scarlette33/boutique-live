FROM python:3.13-slim
WORKDIR /app
COPY app.py kpis.py simulateur.py index.html ./
ENV HOST=0.0.0.0 PORT=8000
USER nobody
CMD ["python", "app.py"]
