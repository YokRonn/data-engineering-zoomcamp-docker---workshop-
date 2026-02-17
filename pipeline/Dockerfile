ARG UV_SOURCE_IMAGE=uv-image:latest

# Stage that contains `uv` (replace UV_SOURCE_IMAGE with your image name)
FROM ${UV_SOURCE_IMAGE} AS uv-stage

# Main runtime image
FROM python:3.13.12-slim

# Copy `uv` from the uv-stage into the runtime image. Update source path if different.
COPY --from=uv-stage /usr/local/bin/uv /usr/local/bin/uv

RUN pip install pandas pyarrow

WORKDIR /code
COPY pipeline.py .

# Run the pipeline script automatically when the container starts
ENTRYPOINT ["python", "pipeline.py"]

ENTRYPOINT ["python", "pipeline.py"]