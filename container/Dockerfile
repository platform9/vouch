FROM ubuntu:22.04

# Runtime needs: envsubst (vouch.sh), python3 with kubernetes, prometheus_client, sanic,
# requests and cryptography (python3-openssl pulls python3-cryptography), and kubectl
# (common_cert.py runs "kubectl certificate approve"). Nothing is compiled, so no
# build-essential / -dev packages; debug tools and mysql-client were unused.
RUN apt-get update -y \
 && apt-get install -y --no-install-recommends \
      ca-certificates curl gettext-base python3 python3-pip python3-openssl \
 && pip install --no-cache-dir kubernetes==36.0.1 prometheus_client==0.25.0 sanic==25.12.0 requests==2.34.2 \
 && apt-get purge -y --auto-remove python3-pip \
 && rm -rf /var/lib/apt/lists/* /root/.cache

RUN curl -fsSL -o /bin/kubectl https://s3.us-west-2.amazonaws.com/amazon-eks/1.34.2/2025-11-13/bin/linux/amd64/kubectl \
 && chmod +x /bin/kubectl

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
