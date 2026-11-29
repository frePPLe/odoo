# -*- coding: utf-8 -*-

from . import controllers

import logging

# Don't log odoo health checks
logging.getLogger("odoo.http.server").addFilter(
    lambda record: "/web/health" not in record.getMessage()
)
