from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    inventory_valuation = fields.Selection(
        related='company_id.inventory_valuation',
        readonly=False,
    )
    inventory_period = fields.Selection(
        related='company_id.inventory_period',
        readonly=False,
    )
    cost_method = fields.Selection(
        related='company_id.cost_method',
        readonly=False,
    )
    account_stock_valuation_id = fields.Many2one(
        related='company_id.account_stock_valuation_id',
        readonly=False,
    )
    account_stock_journal_id = fields.Many2one(
        related='company_id.account_stock_journal_id',
        readonly=False,
    )
    account_production_wip_account_id = fields.Many2one(
        related='company_id.account_production_wip_account_id',
        readonly=False,
    )
    account_production_wip_overhead_account_id = fields.Many2one(
        related='company_id.account_production_wip_overhead_account_id',
        readonly=False,
    )
