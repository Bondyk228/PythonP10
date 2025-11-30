import pandas as pd

# 1. Зчитати Excel
df = pd.read_excel("MemeBook.xlsx")

# 2. Прибрати неповні рядки
df = df.dropna()

# 3. Зберегти в csv / json / xml
df.to_csv("Bondariev.csv", index=False)
df.to_json("Bondariev.json", orient="records", force_ascii=False)
df.to_xml("Bondariev.xml", index=False, parser="etree")

# 4. Обчислення статистики по age
avg_age = df["age"].mean()
min_age = df["age"].min()
max_age = df["age"].max()

print("Average age:", avg_age)
print("Minimum age:", min_age)
print("Maximum age:", max_age)
