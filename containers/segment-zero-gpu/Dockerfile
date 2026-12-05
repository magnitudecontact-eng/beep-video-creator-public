FROM node:22-bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-pip python3-venv chromium ffmpeg git curl ca-certificates fonts-liberation libvulkan1 vulkan-tools && rm -rf /var/lib/apt/lists/*
RUN useradd -m -u 10001 beep && mkdir /work /out && chown beep:beep /work /out
COPY chromium-wrapper /usr/local/bin/beep-chromium
RUN chmod 0755 /usr/local/bin/beep-chromium
ENV CHROME_PATH=/usr/local/bin/beep-chromium
USER beep
WORKDIR /work
COPY --chown=beep:beep run.py /work/run.py
CMD ["python3","/work/run.py"]
