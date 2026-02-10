import pandas as pd
import matplotlib.pyplot as plt


url = "https://raw.githubusercontent.com/unsdsn/world-happiness/master/data/2019.csv"
data = pd.read_csv(url)


print("Dataset Information:")
print(data.info())

print("\n 5 Records:")
print(data.head())


def happiness_category(score):
    if score >= 8:
        return "Very Happy"
    elif score >= 6:
        return "Happy"
    else:
        return "Unhappy"

data["Happiness Category"] = data["Score"].apply(happiness_category)

print("\nCountry-wise Happiness Classification:")
print(data[["Country ", "Score", "Happiness Category"]].head(16))

category_count = data["Happiness Category"].value_counts()
print("\nHappiness Category Count:")
print(category_count)

plt.figure()
category_count.plot(kind="bar")
plt.title("Distribution of Happiness Levels Across Countries")
plt.xlabel("Happiness Category")
plt.ylabel("Number of Countries")
plt.show()

print("\nCountries with Very Low Happiness:")
for index, row in data.iterrows():
    if row["Score"] < 5:
        print(row["Country"], "-", row["Score"])import pandas as pd
import matplotlib.pyplot as plt


url = "https://raw.githubusercontent.com/unsdsn/world-happiness/master/data/2019.csv"
data = pd.read_csv(url)


print("Dataset Information:")
print(data.info())

print("\n 5 Records:")
print(data.head())


def happiness_category(score):
    if score >= 8:
        return "Very Happy"
    elif score >= 6:
        return "Happy"
    else:
        return "Unhappy"

data["Happiness Category"] = data["Score"].apply(happiness_category)

print("\nCountry-wise Happiness Classification:")
print(data[["Country ", "Score", "Happiness Category"]].head(16))

category_count = data["Happiness Category"].value_counts()
print("\nHappiness Category Count:")
print(category_count)

plt.figure()
category_count.plot(kind="bar")
plt.title("Distribution of Happiness Levels Across Countries")
plt.xlabel("Happiness Category")
plt.ylabel("Number of Countries")
plt.show()

print("\nCountries with Very Low Happiness:")
for index, row in data.iterrows():
    if row["Score"] < 5:
        print(row["Country"], "-", row["Score"])