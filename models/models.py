# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class crm_opportunity_retry(models.Model):
#     _name = 'crm_opportunity_retry.crm_opportunity_retry'
#     _description = 'crm_opportunity_retry.crm_opportunity_retry'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

