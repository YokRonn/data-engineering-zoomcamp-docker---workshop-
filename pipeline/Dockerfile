FROM python:3.13-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy project files from host to container
COPY pyproject.toml .
COPY uv.lock .
COPY main.py .
COPY pipeline.py .

# Install dependencies using uv
RUN uv sync

# Run the pipeline
ENTRYPOINT ["uv", "run", "python", "pipeline.py"]