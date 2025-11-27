import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

gdp_cap = [974.58, 5937.03, 6223.37, 4797.23, 12779.38]
life_exp = [43.828, 76.423, 72.301, 42.731, 75.32]
pop = [31_889_923, 3_312_000, 6_154_000, 33_012_000, 127_467_972]
colors = np.random.rand(len(gdp_cap))

plt.scatter(gdp_cap, life_exp, s=np.array(pop)*0.00005, c=colors, cmap='viridis', alpha=0.8)
plt.xscale('log')
plt.xlabel('GDP per Capita [USD]')
plt.ylabel('Life Expectancy [Years]')
plt.title('GDP vs Life Expectancy (Colored Scatter)')
plt.colorbar(label='Random Color Scale')
plt.show()

names = ['United States', 'Australia', 'Japan', 'India', 'Russia', 'Morocco', 'Egypt']
dr =  [True, False, False, False, True, True, True]
cpc = [809, 731, 588, 18, 200, 70, 45]
cars_dict = { 'country':names, 'drives_right':dr, 'cars_per_cap':cpc }
cars = pd.DataFrame(cars_dict)
row_labels = ['US', 'AUS', 'JPN', 'IN', 'RU', 'MOR', 'EG']
cars.index = row_labels
print(cars)

data = {
    'brand': ['Toyota', 'Honda', 'Ford', 'Chevrolet', 'BMW', 'Audi', 'Mercedes-Benz', 'Hyundai', 'Kia', 'Nissan', 'Tesla', 'Toyota', 'Honda', 'Mazda', 'Subaru'],
    'model': ['Corolla', 'Civic', 'Focus', 'Malibu', '320i', 'A4', 'C200', 'Elantra', 'Forte', 'Altima', 'Model 3', 'Prius', 'Accord', '3', 'Impreza'],
    'year': [2021, 2022, 2020, 2021, 2023, 2022, 2023, 2021, 2020, 2022, 2023, 2021, 2022, 2021, 2020],
    'horsepower': [139, 158, 160, 160, 255, 261, 204, 147, 147, 188, 283, 121, 192, 186, 152],
    'fuel_type': ['Gasoline', 'Gasoline', 'Gasoline', 'Gasoline', 'Gasoline', 'Gasoline', 'Gasoline', 'Gasoline', 'Gasoline', 'Gasoline', 'Electric', 'Hybrid', 'Gasoline', 'Gasoline', 'Gasoline'],
    'price_usd': [20000, 22000, 21000, 23000, 42000, 41000, 45000, 19500, 18500, 24500, 42000, 24000, 26500, 21000, 20500]
}
cars = pd.DataFrame(data)
cars = pd.read_csv('cars.csv')
print(cars)
brics[['brand'],['model']]
print(brics)