class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_factor = (100 - discount) / 100.0
        self.price_by_id = dict(zip(products, prices))
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = sum(self.price_by_id[p] * a for p, a in zip(product, amount))
        self.customer_count += 1

        if self.customer_count == self.n:
            self.customer_count = 0
            total *= self.discount_factor

        return float(total)