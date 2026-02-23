FROM python:3.13-slim

WORKDIR /app

# Install uv
RUN pip install uv psycopg2-binary tqdm click pandas sqlalchemy


# Copy project files from host to container
COPY pyproject.toml .
COPY uv.lock .
COPY main.py .
COPY pipeline.py .

# Install dependencies using uv
RUN uv sync

COPY ingest_data.py .

# Run the pipeline
ENTRYPOINT ["uv", "run", "python", "ingest_data.py"]