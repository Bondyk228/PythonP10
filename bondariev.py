# Bondariev VIachslav 221 OFF P10
import pandas as pd # імпортуємо бібліотеку pandas

# Читаємо дані з Excel файлу
df = pd.read_excel("MemeBook.xlsx")

# прибираємо пусті рядки
df = df.dropna()

# Зберігаємо дані у різних форматах
df.to_csv("Bondariev.csv", index=False)
df.to_json("Bondariev.json", orient="records", force_ascii=False)
df.to_xml("Bondariev.xml", index=False, parser="etree")

# Виконуємо простий аналіз даних
avg_age = df["age"].mean()
min_age = df["age"].min()
max_age = df["age"].max()

# Виводимо результати аналізу
print("Average age:", avg_age)
print("Minimum age:", min_age)
print("Maximum age:", max_age)
