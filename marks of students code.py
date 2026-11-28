import pandas as pd
data = {"languages" : ["Urdu","spanish","german","sindhi"] ,"Marks" : [12,45,55,18]}
df= pd.DataFrame(data)
import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
plt.bar(df["languages"],df["Marks"], edgecolor='black', color='skyblue')
plt.title("languages marks of students")
plt.xlabel("students")
plt.ylabel("marks")
plt.show()
