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

# Vistas obsoletas de módulos de terceros (ingadhoc/OCA) que no podemos tocar en su
# repo. Se borran acá porque account_ux carga antes que la mayoría de los módulos
# que validan esas vistas padre (por ejemplo account_accountant_ux sobre el
# formulario de contactos, roto por account_multicompany_ux.view_partner_property_form
# que usa property_payment_term_ids).
THIRD_PARTY_OBSOLETE_VIEWS = (
    "account_multicompany_ux.product_normal_form_view",
    "account_multicompany_ux.product_template_form_view",
    "account_multicompany_ux.view_category_property_form",
    "account_multicompany_ux.view_partner_property_form",
    "account_multicompany_ux.view_property_account_id_form",
    "account_multicompany_ux.view_property_credit_form",
    "account_multicompany_ux.view_property_credit_limit_form",
    "account_multicompany_ux.view_property_position_id_form",
    "account_multicompany_ux.view_property_pricelist_id_form",
    "account_multicompany_ux.view_property_term_id_form",
    "account_multicompany_ux.view_res_company_account_property_form",
    "account_multicompany_ux.view_standard_price_form",
    "product_brand.product_view_kanban_catalog",
    "product_catalog_tree.product_search_form_view_supplier",
    "product_cost_security.product_product_tree_view",
    "product_cost_security.product_template_tree_view",
    "sale_ux.report_report_saleorder_document_inherit_sale_management",
)


def migrate(cr, version):
    for xmlid in OBSOLETE_VIEWS + THIRD_PARTY_OBSOLETE_VIEWS:
        _logger.info("account_ux pre-migration: borrando vista obsoleta %s", xmlid)
        util.remove_view(cr, xmlid, silent=True)
