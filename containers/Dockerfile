FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 PUPPETEER_SKIP_DOWNLOAD=true
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl git xz-utils unzip zip build-essential python3 python3-venv python3-dev ffmpeg fontconfig fonts-dejavu-core fonts-liberation fonts-noto-core libespeak-ng1 espeak-ng libsndfile1 libglib2.0-0 libgl1 libegl1 libgl1-mesa-dri mesa-vulkan-drivers xvfb xauth libopengl0 libgomp1 libxkbcommon0 libnss3 libatk-bridge2.0-0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2t64 libpango-1.0-0 libcairo2 libx11-xcb1 libxcursor1 libxinerama1 libxi6 libxrender1 x11-utils libxss1 libxtst6 libdrm2 libdbus-1-3 libgtk-3-0t64 blender poppler-utils openslide-tools libopenslide0 && rm -rf /var/lib/apt/lists/*
ARG NODE_VERSION=22.14.0
RUN set -eu; case "$(uname -m)" in aarch64) NODE_ARCH=arm64;; x86_64) NODE_ARCH=x64;; *) exit 1;; esac; cd /tmp; curl -fSLO "https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-${NODE_ARCH}.tar.xz"; curl -fSLO "https://nodejs.org/dist/v${NODE_VERSION}/SHASUMS256.txt"; grep " node-v${NODE_VERSION}-linux-${NODE_ARCH}.tar.xz$" SHASUMS256.txt | sha256sum -c -; tar -xJf "node-v${NODE_VERSION}-linux-${NODE_ARCH}.tar.xz" -C /usr/local --strip-components=1; rm node-v*.tar.xz SHASUMS256.txt
WORKDIR /opt/beep/library
COPY . .
COPY containers/entrypoint.sh /usr/local/bin/beep-entrypoint
RUN chmod +x /usr/local/bin/beep-entrypoint
ENTRYPOINT ["/usr/local/bin/beep-entrypoint"]
ENV DISPLAY=:99 LIBGL_ALWAYS_SOFTWARE=1
ENV BVC_WORK=/opt/beep/runtime BVC_PROFILE=/opt/beep/runtime/profile.json
CMD ["python3", "scripts/setup-machine.py", "install", "--work", "/opt/beep/runtime", "--all"]
