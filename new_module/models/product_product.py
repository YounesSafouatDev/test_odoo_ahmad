# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, api


class ProductProduct(models.Model):
    _inherit = "product.product"

    count_product_warranty = fields.Integer(compute="_compute_product_warranty")

    @api.depends('project_id')
    def _compute_product_warranty(self):
        for rec in self:
            active_warranties = len(self.env['product.warranty'].search([("product_id", "=", rec.product_id.id), ("state", '=', "active")]))
            rec.count_product_warranty = active_warranties
