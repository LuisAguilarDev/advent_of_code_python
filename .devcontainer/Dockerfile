FROM mcr.microsoft.com/devcontainers/python:3-3.15-trixie

# Install uv (fast Python package manager) from the official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /workspace

COPY requirements.txt .
RUN uv pip install --system --no-cache -r requirements.txt
