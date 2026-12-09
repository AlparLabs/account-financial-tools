import logging

from odoo.upgrade import util

_logger = logging.getLogger(__name__)

# Vistas que existían en 18.0 y ya no están en 19.0. Hay que borrarlas antes de
# cargar el módulo: si no, quedan activas hasta el final de la actualización y
# rompen la validación de la vista padre porque usan campos que en 19.0 ya no
# existen.
OBSOLETE_VIEWS = (
    "account_ux.view_account_move_change_rate",
    "account_ux.view_res_config_settings",
)


def migrate(cr, version):
    for xmlid in OBSOLETE_VIEWS:
        _logger.info("account_ux pre-migration: borrando vista obsoleta %s", xmlid)
        util.remove_view(cr, xmlid, silent=True)
