# calculator.py

def compute(input_data):
    """
    input_data: dict，键为输入字段名，值为用户输入的值
    返回: dict，键为输出字段名，值为计算结果
    """
    # 1. 准备 VLOOKUP 数据源（实际应用中可从文件或数据库读取）
    price_table = {
        "电脑": 5000,
        "鼠标": 100,
        "键盘": 1500,
    }

    # 2. 提取输入
    product = input_data.get("product", "")
    quantity = float(input_data.get("quantity", 0))
    member_level = input_data.get("member_level", "普通")

    # 3. 执行公式（对应 Sheet2 的每一行）
    # 公式1: C1 = VLOOKUP(product, price_table, 2, FALSE)
    unit_price = price_table.get(product, 0)  # 找不到返回0

    # 公式2: C2 = IF(member_level="VIP", 0.8, IF("钻石",0.7,1))
    if member_level == "VIP":
        discount = 0.8
    elif member_level == "钻石":
        discount = 0.7
    else:
        discount = 1.0

    # 公式3: C3 = quantity * unit_price * discount
    total = quantity * unit_price * discount

    # 4. 返回输出字段（与前端约定好的键名）
    return {
        "unit_price": unit_price,
        "discount": discount,
        "total": total,
    }