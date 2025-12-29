# -*- coding: utf-8 -*-

import logging
from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError

_logger = logging.getLogger(__name__)


class CrmLeadRetryWizard(models.TransientModel):
    _name = 'crm.lead.retry.wizard'
    _description = "Retry and recover lost CRM opportunities"

    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")

    operation_mode = fields.Selection(
        [
            ('export', 'Export'),
            ('import', 'Import'),
        ],
        string="Mode",
        default='export'
    )

    file = fields.Binary(string="Upload File")

    def action_generate(self):
        _logger.info('Hello Wizard')
