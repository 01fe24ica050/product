def test_format_product_info_with_different_values():
    result = format_product_info(202, "smartphone", 10, 499.5)
    expected = (
        "product Information:\n"
        "ID : 202\n"
        "Name : smartphone\n"
        "Quantity: 10\n"
        "price: $499.50"
    )
    assert result == expected
