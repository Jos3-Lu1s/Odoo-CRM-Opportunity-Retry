# -*- coding: utf-8 -*-
# from odoo import http


# class CrmOpportunityRetry(http.Controller):
#     @http.route('/crm_opportunity_retry/crm_opportunity_retry', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/crm_opportunity_retry/crm_opportunity_retry/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('crm_opportunity_retry.listing', {
#             'root': '/crm_opportunity_retry/crm_opportunity_retry',
#             'objects': http.request.env['crm_opportunity_retry.crm_opportunity_retry'].search([]),
#         })

#     @http.route('/crm_opportunity_retry/crm_opportunity_retry/objects/<model("crm_opportunity_retry.crm_opportunity_retry"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('crm_opportunity_retry.object', {
#             'object': obj
#         })

