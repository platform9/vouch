# pylint: disable=too-few-public-methods

import base64
import logging
import os
import re

from kubernetes import client as kclient
from kubernetes import config as kconfig

from sanic import Sanic, response
from sanic.exceptions import SanicException

from common_cert import TimeoutApiClient

LOG = logging.getLogger(__name__)


def get_cas(request):
        """
        Get the list of all active root CAs
        """

        LOG.info('Fetching list of current ca certificates')

        try:
            kconfig.load_kube_config()
        except kconfig.ConfigException:
            kconfig.load_incluster_config()

        v1 = kclient.CoreV1Api(TimeoutApiClient())
        namespace = os.environ["NAMESPACE"]

        active_ca = []
        try:
            secrets = v1.list_namespaced_secret(namespace=namespace)
        except Exception as e:
            LOG.error('Could not fetch CA certs from kubernetes: %s', e)
            raise SanicException("Could not fetch CA certs from kubernetes", status_code=500)

        if secrets and secrets.items:

            pattern = '^v\d+-ca-secret$'
            for secret in secrets.items:
                if re.search(pattern, secret.metadata.name):
                    data_b64 = secret.data["ca.crt"]
                    data = base64.b64decode(data_b64)
                    active_ca.append(str(data.decode()))

        return response.json(active_ca)
