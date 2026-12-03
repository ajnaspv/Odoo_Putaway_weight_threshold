from odoo import models

class StockLocation(models.Model):
    _inherit = 'stock.location'


    def _get_putaway_strategy(self, product, quantity=0, package=None, packaging=None, additional_qty=None):
        """Checking the product weight
        if > 20kg return heavy stock location
        or else return the normal flow."""
        if product.weight>20:
            print("20kg")
            heavy_loc = self.env.ref('putaway_weight_threshold.demo_storage_location_heavy_rack')
            print(self.env.ref('putaway_weight_threshold.demo_storage_location_heavy_rack'))
            return heavy_loc

        else:
            return super()._get_putaway_strategy(product, quantity=0, package=None, packaging=None, additional_qty=None)