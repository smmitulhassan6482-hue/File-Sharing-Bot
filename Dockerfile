FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
CMD sh -c "python3 -m http.server 8080 & python3 main.py"
