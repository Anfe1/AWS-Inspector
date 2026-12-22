FROM python:3.11.7-slim
WORKDIR /aws_resource_compliance
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "compliance.py"]
