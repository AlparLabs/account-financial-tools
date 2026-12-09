import logging

from odoo.upgrade import util

_logger = logging.getLogger(__name__)

# Vistas que existían en 18.0 y ya no están en 19.0. Hay que borrarlas antes de
# cargar el módulo: si no, quedan activas hasta el final de la actualización y
# rompen la validación de la vista padre cuando otro módulo la hereda (por ejemplo
# stock_picking_invoice_link sobre account.view_move_form), porque usan campos que
# en 19.0 ya no existen (allow_move_with_valuation_cancelation).
OBSOLETE_VIEWS = ("stock_account_ux.view_move_form",)


def migrate(cr, version):
    for xmlid in OBSOLETE_VIEWS:
        _logger.info("stock_account_ux pre-migration: borrando vista obsoleta %s", xmlid)
        util.remove_view(cr, xmlid, silent=True)
