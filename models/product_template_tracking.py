from odoo import models, fields, api

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    @api.model
    def _register_hook(self):
        res = super()._register_hook()

        field_types = (
            fields.Char,
            fields.Float,
            fields.Boolean,
            fields.Many2one,
            fields.One2many,
            fields.Date,
            fields.Datetime,
            fields.Selection,
        )

        # Activar tracking antes de que el modelo quede congelado
        for fname, field in self._fields.items():
            if isinstance(field, field_types):
                field.tracking = True

        return res
