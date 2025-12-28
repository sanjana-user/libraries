import matplotlib.pyplot as plt
import numpy as np

# print(matplotlib.__version__)

#use numpy arrays instead of python lists
x1 = np.array([2024, 2025, 2026, 2027])
y1 = np.array([15, 13, 23, 10])
y2 = np.array([2, 20, 20, 30])

#create a dictionary
plot_style = dict(marker = ".",
          markersize = 30, 
          markerfacecolor = "#1cd3fc", 
          markeredgecolor = "#1cd3fc",
          linestyle = "solid",
          linewidth = "2",)

plt.title("Class size", fontsize = 20, 
          family = "Arial",
          fontweight = "bold",
          color = "black")
plt.xlabel("Year")
plt.ylabel("Students")
plt.tick_params(axis="both",
                colors = "#2dbefc") #for tick parameters (values on x and y axis)

#grid, reference lines
plt.grid(axis = "y",
        linewidth = 3,
        color = "lightgray",
        linestyle="dotted")

plt.plot(x1, y1, color = "red", **plot_style) #visit matplotlib markers online, ms and mfc shortcuts
plt.plot(x1, y2, color = "blue", **plot_style)
plt.show()

#Bar chart 
categories = np.array(["Grains", "Fruits", "Proteins", "Diary", "Sweets"])
values = [4,3,2,5,3]
plt.title("Daily Consumption")
plt.xlabel("Food")
plt.ylabel("Quantity")

plt.bar(categories, values)
plt.show()

#Pie chart
categories = ["Grains", "Fruits", "Proteins", "Diary", "Sweets"]
values = np.array([4,3,2,5,3])
colors = ["red", "yellow", "blue", "green"]
plt.pie(values, labels = categories,
        autopct = "1.1f%%",
        colors = colors,
        explode = [0,0,0,0,0.2],
        shadow = True,
        startangle = 180)

plt.title("Daily Consumption_pie")

plt.show

#scatter plot 
x = np.array([0,1,1,2,3,4,5,6,7,7,8])
y=[55,43,76,12,56,45,90,56,67,78,98]

plt.scatter(x,y, color = "skyblue",
            alpha = 0.5,
            s = 200)
plt.title("Test Squares")
plt.xlabel("Hours Studied")
plt.ylabel("Grade")

plt.show()

#Histogram

scores = np.random.normal(loc=50, scale = 10, size = 100)
scores = np.clip(scores, 0, 100)
plt.hist(scores, bins = 10)
plt.title("Exam Scores")
plt.xlabel("Score")
plt.ylabel("No of Students")
plt.show()

#subplots
x = np.array([1,2,3,4,5])
figure, axes = plt.subplots(2,2) # (rows, columns)
axes[0,0].plot(x, x*2, color = "red")
axes[0,0].set_title("x*2")

axes[0,1].bar(x, x**2, color = "blue")
axes[0,1].set_title("x**2")

axes[1,0].hist(x, x**3, color = "green")
axes[1,0].set_title("x**3")

axes[1,1].plot(x, np.exp(x), color = "yellow")
axes[1,1].set_title("e**x")

plt.tight_layout()
plt.show()






