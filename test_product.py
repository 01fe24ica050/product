from product import format_product_info
def test_format_product_info_with_different_values():
    result = format_product_info(101, "Laptop", 5, 799.99)
    expected = (
        "Product Information:\n"
        "ID : 101\n"
        "Name : Laptop\n"
        "Quantity : 5\n"
        "Price : $799.99"
    )
    assert result == expected