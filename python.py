# from flask import request, jsonify
import numpy as np



sleep = np.array([7.5, 5.0, 8.0, 6.0, 7.0])
productivity = np.array([7.5, 5.0, 8.0, 6.0, 7.0])
print("Средний сон", np.mean(sleep))
print("Продуктиновсть сна", np.mean(productivity))


correlaction = np.corrcoef(sleep, productivity)[0,1]
print("Связь сна и продуктивность", round(correlaction,2))

coef = np.polyfit(sleep, productivity, 1)
predict = np.poly1d(coef)
print("Прогноз при 7 часах сна", round(predict(7),2))


a = np.array([1, 2, 3])
print(a * 2)
