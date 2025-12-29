# -*- coding: utf-8 -*-
{
    'name': "CRM Opportunity Retry",

    'summary': "Retry and recover lost CRM opportunities",

    "description": """
    
    This module allows users to recover lost CRM opportunities by retrying them
    through the import of an Excel file.

    A new opportunity is created based on a lost one, keeping the original record
    intact and moving the new opportunity to the appropriate sales stage.
    """,


    'author': "Jose Luis Bautista",
    'website': "https://github.com/Jos3-Lu1s",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Sales/CRM',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','crm'],

    # always loaded
    "data": [
        "security/ir.model.access.csv",
        "views/res_config_settings_views.xml",
        "views/crm_lead_views_js_class_inherit.xml",
        "wizards/crm_lead_retry_wizard.xml"
    ],

    'assets':{
        'web.assets_backend':[
            'crm_opportunity_retry/static/src/**/*',
        ],
    },

    "license": "LGPL-3",
    'installable': True,
    'application': False,
    'auto_install': False,
}

