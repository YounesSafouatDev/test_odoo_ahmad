# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    

    def check_active(self):
        for rec in self:
            for line in rec.order_line:
                active_warranties = len(self.env['product.warranty'].search([("product_id", "=", line.product_id.id), ("state", '=', "active")]))
            
