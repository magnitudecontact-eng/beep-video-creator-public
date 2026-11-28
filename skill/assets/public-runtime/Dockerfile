FROM python:3.11-slim-trixie AS python-runtime
FROM node:22-trixie-slim
COPY --from=python-runtime /usr/local /usr/local
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg fonts-dejavu-core fonts-noto-core ca-certificates build-essential pkg-config libglib2.0-0 libgl1 chromium && rm -rf /var/lib/apt/lists/*
RUN python3 -c 'import sys; assert sys.version_info >= (3,10)' && ffmpeg -version && node --version
ENV REMOTION_CHROME_EXECUTABLE=/usr/bin/chromium
WORKDIR /work
CMD ["bash"]
