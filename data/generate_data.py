import pandas as pd
import numpy as np
import random

# Set seed for reproducibility (so your random numbers are same as mine)
np.random.seed(42)

def generate_laptop_data(n=1000):
    brands = ['Dell', 'HP', 'Lenovo', 'Asus', 'Apple', 'Acer', 'MSI']
    processors = ['i3', 'i5', 'i7', 'i9', 'Ryzen 3', 'Ryzen 5', 'Ryzen 7', 'M1', 'M2']
    rams = [4, 8, 16, 32, 64]
    storages = [256, 512, 1024, 2048]
    gpus = ['None', 'GTX 1650', 'RTX 3050', 'RTX 3060', 'RTX 4060', 'RTX 4090']
    
    data = []
    
    for _ in range(n):
        brand = random.choice(brands)
        processor = random.choice(processors)
        ram = random.choice(rams)
        storage = random.choice(storages)
        gpu = random.choice(gpus)
        
        # Base price logic
        price = 30000  # Base price
        
        # Brand premium
        if brand == 'Apple': price += 40000
        if brand == 'MSI': price += 10000
        
        # Specs impact
        if 'i3' in processor or 'Ryzen 3' in processor: price += 5000
        elif 'i5' in processor or 'Ryzen 5' in processor: price += 15000
        elif 'i7' in processor or 'Ryzen 7' in processor: price += 30000
        elif 'i9' in processor: price += 50000
        elif 'M1' in processor: price += 35000
        elif 'M2' in processor: price += 50000
        
        price += (ram * 1500)
        price += (storage * 10)
        
        if gpu == 'GTX 1650': price += 10000
        elif gpu == 'RTX 3050': price += 15000
        elif gpu == 'RTX 3060': price += 25000
        elif gpu == 'RTX 4060': price += 35000
        elif gpu == 'RTX 4090': price += 80000
        
        # Add some random noise (market fluctuation)
        price += np.random.randint(-2000, 2000)
        
        data.append([brand, processor, ram, storage, gpu, price])
        
    df = pd.DataFrame(data, columns=['Brand', 'Processor', 'RAM_GB', 'Storage_GB', 'GPU', 'Price_INR'])
    return df

if __name__ == "__main__":
    df = generate_laptop_data()
    df.to_csv('laptops.csv', index=False)
    print("Dataset created: laptops.csv")
    print(df.head())