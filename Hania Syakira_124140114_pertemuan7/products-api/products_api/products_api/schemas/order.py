
from marshmallow import Schema, fields, validate


class OrderSchema(Schema):
    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(required=True)
    product_name = fields.String(required=True)
    quantity = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )
    total_price = fields.Float(
        required=True,
        validate=validate.Range(min=0.01)
    )
    status = fields.String(
        validate=validate.OneOf(
            ['pending', 'processing', 'completed', 'cancelled']
        )
    )
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class OrderCreateSchema(OrderSchema):
    pass


class OrderUpdateSchema(Schema):
    product_name = fields.String()
    quantity = fields.Integer(validate=validate.Range(min=1))
    total_price = fields.Float(validate=validate.Range(min=0.01))
    status = fields.String(
        validate=validate.OneOf(
            ['pending', 'processing', 'completed', 'cancelled']
        )
    )
