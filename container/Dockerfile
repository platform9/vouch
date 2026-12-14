FROM ubuntu:jammy-20261114.1@sha256:b000e69a50ff940390233025e7a337fb8469b509e2334fa4d018ac30f3e18cdb

# kubectl is run by vouch/common_cert.py to approve CSRs. Keep it on the newest
# EKS build of the cluster's minor version, and update the checksum with it.
ARG KUBECTL_URL=https://s3.us-west-2.amazonaws.com/amazon-eks/1.34.13/2026-12-04/bin/linux/amd64/kubectl
ARG KUBECTL_SHA256=687752dbda2432e840c827d359631729a2c5ac1e6ae6b50128ca81e3ed04cb10

# Runtime packages only: no compiler, -dev packages or debug tools, and
# none of jq, mysql-client or pip, which vouch never runs (pip is removed
# once the Python packages are in). The pip
# packages are wheels or pure Python, so nothing is compiled here.
# The satisfy line requires fixed versions of packages the pinned base ships
# with known CVEs (CVE-2026-136270 in glibc); it fails the build if the
# archive cannot supply them.
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      gettext-base \
      ca-certificates \
      curl \
      python3-pip \
      python3-openssl \
 && apt-get -y --no-install-recommends satisfy "libc6 (>= 2.35-0ubuntu3.19), libc-bin (>= 2.35-0ubuntu3.19)" \
 && curl -fsSL -o /bin/kubectl "$KUBECTL_URL" \
 && echo "$KUBECTL_SHA256  /bin/kubectl" | sha256sum -c - \
 && chmod +x /bin/kubectl \
 && pip3 install --no-cache-dir \
      kubernetes==36.0.1 \
      prometheus_client==0.25.0 \
      sanic==25.12.0 \
      requests==2.34.2 \
 && apt-get purge -y --auto-remove python3-pip \
 && rm -rf /var/lib/apt/lists/* /root/.cache

# install vouch
#COPY vouch-sdist.tgz vault-sdist.tgz /tmp/
#RUN pip install --no-cache-dir /tmp/vouch-sdist.tgz \
# /tmp/vault-sdist.tgz \
# && rm -f /tmp/vouch-sdist.tgz /tmp/vault-sdist.tgz \
# && ln -s /usr/local/bin/init-region /root/init-region \
######### && ln -s /usr/local/bin/renew-token /root/renew-token

RUN mkdir -p /templates /vouch /root
COPY vouch/* /vouch/
COPY templates/* /templates/
COPY etc/ /etc
COPY scripts/ /

# init-region must be in this specific place
COPY scripts/init-region /root/init-region

ARG APP_METADATA
LABEL com.platform9.app_metadata=${APP_METADATA}
ARG VERSION
LABEL com.platform9.pf9_version=${VERSION}
ARG BUILD_ID
LABEL com.platform9.build=${BUILD_ID}
LABEL com.platform9.version="${VERSION}-${BUILD_ID}"
ARG BRANCH
LABEL com.platform9.branch=${BRANCH}

ENTRYPOINT ["/vouch.sh"]
