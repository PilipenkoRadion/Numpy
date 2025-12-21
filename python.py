# # from flask import request, jsonify
# import numpy as np


# # sleep = np.array([7.5, 5.0, 8.0, 6.0, 7.0])
# # productivity = np.array([7.5, 5.0, 8.0, 6.0, 7.0])
# # print("Средний сон", np.mean(sleep))
# # print("Продуктиновсть сна", np.mean(productivity))


# # correlaction = np.corrcoef(sleep, productivity)[0,1]
# # print("Связь сна и продуктивность", round(correlaction,2))

# # coef = np.polyfit(sleep, productivity, 1)
# # predict = np.poly1d(coef)
# # print("Прогноз при 7 часах сна", round(predict(7),2))


# a = np.array([1, 2, 3])
# print(a * 2)


# data = [1, 2, 3, 4, 5] # Это просто список
# arr = np.array(data)
# print(arr)
# print(arr.shape)
# print(arr.dtype)
# print(arr.ndim)


# # # Это уже массив
# arr2 = np.array([1, 2, 3, 4, 5])
# print(arr2)
# print(arr2.shape)
# print(arr2.dtype)
# print(arr2.ndim)

# # Задаём определённй тип данных
# arr3 = np.array([1, 2, 2, 3, 4, 5, 6, 7], dtype=np.float32)
# print(arr3)  # элементы массива
# print(arr3.shape)  # форма массива
# print(arr3.dtype)  # тип данных
# print(arr3.ndim)  # число измерений
# print(len(arr3))  # длина массива
# print(arr3.size)  # всего элементов


# arr3 = arr3.astype(np.int64) # Приводим все елементы к типу integer или можем привести к другом типу данных
# print(arr3)
# print(arr3.dtype)
# print(arr3.ndim)


# arr2 = np.array([1, 2, 3, 4, 5, 6])
# print(arr2.ndim)
# a2 = arr2.reshape(1, 6)
# print(a2)
# print(a2.ndim)


# list = np.array([1, 2, 3, 4, 5], dtype=np.float64)
# print(list)
# print(list.ndim)
# print(list.shape)
# print(list.size)
# print(len(list)) # Не путать size и list да они выводят одинаковые параметры но это две разных функции  size это количество всего элементов всего в списке

# list_int = list.astype(np.int64)
# print(list_int.ndim)
# print(list_int.shape)




# # name2_2= np.array([1, 2, 3, 4, 5,6])
# name = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# name1 = name.reshape(1,1,1,9)
# print(name1.ndim)
# print(name.ndim)
# # name2 = name2_2.reshape(1,6)
# # print(name1, name2)
# # print(name1.ndim)
# # print(name2.ndim)


# list_array = np.array([1,2,3,4,5])
# print(list_array * 1000)



























