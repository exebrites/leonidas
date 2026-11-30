import unittest
from decimal import Decimal

from fastapi import HTTPException
from pydantic import ValidationError
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base
from products import (
    Product,
    ProductInput,
    create_product,
    delete_product,
    list_products,
    read_product,
    replace_product,
)


class ProductCrudTests(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        Base.metadata.create_all(bind=self.engine)
        self.session_factory = sessionmaker(bind=self.engine, expire_on_commit=False)
        self.db: Session = self.session_factory()

    def tearDown(self) -> None:
        self.db.close()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def test_create_list_and_read_product(self) -> None:
        created = create_product(
            ProductInput(name="  Notebook  ", price=Decimal("12.50")), self.db
        )

        self.assertEqual(created.name, "Notebook")
        self.assertEqual(created.stock, 0)
        self.assertEqual(created.price, Decimal("12.50"))
        self.assertEqual(list_products(self.db), [created])
        self.assertEqual(read_product(created.id, self.db).id, created.id)

    def test_replace_product_persists_all_mutable_fields(self) -> None:
        created = create_product(
            ProductInput(name="Notebook", price=Decimal("12.50")), self.db
        )

        updated = replace_product(
            created.id,
            ProductInput(
                name="Planner",
                description="Dated planner",
                price=Decimal("18.99"),
                stock=4,
            ),
            self.db,
        )

        self.assertEqual(updated.name, "Planner")
        self.assertEqual(updated.description, "Dated planner")
        self.assertEqual(updated.price, Decimal("18.99"))
        self.assertEqual(updated.stock, 4)
        self.assertEqual(self.db.get(Product, created.id).name, "Planner")

    def test_delete_product_and_report_missing_records(self) -> None:
        created = create_product(
            ProductInput(name="Notebook", price=Decimal("12.50")), self.db
        )

        response = delete_product(created.id, self.db)

        self.assertEqual(response.status_code, 204)
        with self.assertRaises(HTTPException) as error:
            read_product(created.id, self.db)
        self.assertEqual(error.exception.status_code, 404)

    def test_missing_product_cannot_be_updated_or_deleted(self) -> None:
        payload = ProductInput(name="Notebook", price=Decimal("12.50"))

        with self.assertRaises(HTTPException) as update_error:
            replace_product(999, payload, self.db)
        self.assertEqual(update_error.exception.status_code, 404)

        with self.assertRaises(HTTPException) as delete_error:
            delete_product(999, self.db)
        self.assertEqual(delete_error.exception.status_code, 404)

    def test_product_input_rejects_invalid_values(self) -> None:
        for values in (
            {"name": "  ", "price": Decimal("1.00")},
            {"name": "Notebook", "price": Decimal("-1.00")},
            {"name": "Notebook", "price": Decimal("1.001")},
            {"name": "Notebook", "price": Decimal("1.00"), "stock": -1},
        ):
            with self.subTest(values=values), self.assertRaises(ValidationError):
                ProductInput(**values)


if __name__ == "__main__":
    unittest.main()
