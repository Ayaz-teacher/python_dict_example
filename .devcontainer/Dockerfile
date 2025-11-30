FROM python:3.14-slim

RUN apt-get update && apt-get install -y \
    git \
    curl \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /workspaces/app

RUN python -m pip install --upgrade pip

CMD ["python"]
