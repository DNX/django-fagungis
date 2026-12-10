# A bare Ubuntu server reachable over SSH, used to test fagungis setup and deploy.
ARG UBUNTU_VERSION=24.04
FROM ubuntu:${UBUNTU_VERSION}
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends openssh-server sudo tzdata \
    && rm -rf /var/lib/apt/lists/* \
    && printf "#!/bin/sh\nexit 0\n" > /usr/sbin/policy-rc.d \
    && mkdir -p /run/sshd \
    && useradd -m -s /bin/bash deploy \
    && echo 'deploy ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/deploy
COPY id_ed25519.pub /home/deploy/.ssh/authorized_keys
RUN chown -R deploy:deploy /home/deploy/.ssh && chmod 700 /home/deploy/.ssh
EXPOSE 22 80
CMD ["/usr/sbin/sshd", "-D", "-e"]
