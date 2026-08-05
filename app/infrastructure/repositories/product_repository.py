from app.infrastructure.models.product_model import ProductModel


class ProductRepository:


    def find_all(self):

        return ProductModel.query.all()


    def find_by_id(
        self,
        product_id
    ):

        return ProductModel.query.get(
            product_id
        )
