
from odoo import models, fields


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    crm_lost_stage_id = fields.Many2one(
        'crm.stage',
        string="Lost Opportunity Stage",
        config_parameter='crm.lost_stage_id'
    )
    
    crm_retry_stage_id = fields.Many2one(
        'crm.stage',
        string="Opportunity Retry Stage",
        config_parameter='crm.retry_stage_id'
    )