from odoo import fields, models, api
from dateutil.relativedelta import relativedelta
from odoo.exceptions import ValidationError


class ProductWarranty(models.Model):


    _name = 'product.warranty'
    _description = 'product warranty'


    name = fields.Char(string="Warranty name")
    product_id = fields.Many2one("product.product", string="Product", required=True)

    start_date = fields.Date(string="Start date", required=True, default=fields.Date.today())

    duration_months = fields.Integer(string="Duration", required=True, default=12)
    end_date = fields.Date("End Date", compute="_compute_end_date")
    state = fields.Selection([('active', 'active'),('expired', 'expired'),], string='State', default="active")
    currency_id = fields.Many2one(
        comodel_name='res.currency',
        string="Currency",
    )
    price = fields.Monetary(string="Price ", currency_field='currency_id')


    @api.depends("start_date", "duration_months")
    def _compute_end_date(self):
        for rec in self:
            if rec.start_date and rec.duration_months:
                rec.end_date = rec.start_date + relativedelta(months=record.duration_months)


    def check_if_expired(self,):
        products = self.env["product.warranty"].search([])
        for rec in products:
            if rec.end_date < fields.Date.today():
                rec.write({"state": "expired"})

            rec.message_post(
                    # partner_ids=[to_send_partner.id],
                    # author_id=author_id,
                    # email_from=self._get_email_from(options),
                    body="messae",
                    subject="message",
                )

    @api.constrains('date_end')
    def _check_date_end(self):
        for record in self:
            active_products = self.env['product.warranty'].search([("state", "=", "active"), ("product_id", "=", record.product_id.id)])
            number_products_active = len(active_products)
            if number_products_active == 2 and ProductWarranty.diff_month(record.date_start, fields.Date.today()) < 1:
                raise ValidationError("You cannot pass two active ")

    @staticmethod
    def diff_month(d1, d2):
        return (d1.year - d2.year) * 12 + d1.month - d2.month

    