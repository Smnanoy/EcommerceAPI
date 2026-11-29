from django.core.management.base import BaseCommand
from products.models import Category, Product

DATA = {
    'Electronics': [
        ('Wireless Earbuds', 'Bluetooth 5.3 earbuds with charging case', 1299.00, 50),
        ('Smart Watch', 'Fitness tracker with heart rate monitor', 2499.00, 30),
        ('Power Bank 20000mAh', 'Fast-charging portable charger', 999.00, 80),
        ('Bluetooth Speaker', 'Waterproof portable speaker', 1599.00, 40),
        ('Gaming Mouse', 'RGB mouse with adjustable DPI', 799.00, 60),
    ],
    'Clothing': [
        ('Plain White T-Shirt', '100% cotton crew neck tee', 249.00, 120),
        ('Denim Jeans', 'Slim fit stretch denim', 899.00, 70),
        ('Hoodie', 'Fleece pullover hoodie', 699.00, 55),
        ('Running Shorts', 'Lightweight quick-dry shorts', 349.00, 90),
        ('Baseball Cap', 'Adjustable cotton cap', 199.00, 100),
    ],
    'Home & Kitchen': [
        ('Non-stick Frying Pan', '26cm pan with heat-resistant handle', 549.00, 45),
        ('Electric Kettle', '1.7L stainless steel kettle', 699.00, 35),
        ('Rice Cooker', '1.8L rice cooker with steamer', 1299.00, 25),
        ('Dinnerware Set', '16-piece ceramic dinnerware set', 1499.00, 20),
        ('LED Desk Lamp', 'Dimmable lamp with USB port', 599.00, 65),
    ],
    'Books & Stationery': [
        ('Spiral Notebook', 'A5 notebook, 100 pages', 79.00, 200),
        ('Gel Pen Set', 'Set of 12 assorted colors', 149.00, 150),
        ('Backpack', 'Water-resistant 20L school backpack', 899.00, 50),
        ('Desk Organizer', 'Wooden multi-compartment organizer', 349.00, 40),
        ('Sticky Notes Pack', 'Pack of 6 pastel pads', 99.00, 180),
    ],
}


class Command(BaseCommand):
    help = 'Add sample e-commerce products'

    def handle(self, *args, **kwargs):
        count = 0
        for category_name, items in DATA.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for name, description, price, stock in items:
                _, created = Product.objects.get_or_create(
                    name=name,
                    defaults={'description': description, 'price': price,
                              'stock': stock, 'category': category},
                )
                count += created
        self.stdout.write(self.style.SUCCESS(f'Added {count} products'))