{
    'name': 'Show Inventory Valuation Settings',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Accounting',
    'author': 'Harry Chang',
    'summary': 'Display core inventory valuation settings on the accounting settings page.',
    'description': """
        This module brings back the Global Inventory Valuation and Cost Method settings to the Accounting settings page.
    """,
    'depends': ['account', 'stock_account'],
    'data': [
        'views/res_config_settings_views.xml',
        'views/stock_account_menu.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
