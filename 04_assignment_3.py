#Q1

from matplotlib.pyplot import axis
import pandas as pd
import numpy as np

# arr = np.random.randint(1, 101, size=(3, 3))
# print(arr)
# min=arr.min()
# max=arr.max()
# print(min,max)

# normalized = (arr - min) / (max-min)
# print("\narray normalized:",normalized)


########################################################################

#Q2
# arr = np.random.randint(1, 101, size=10)
# print("Array:", arr)

# x = int(input("Enter number: "))

# distances = np.abs(arr - x)
# nearest_index = np.argmin(distances)
# nearest_number = arr[nearest_index]

# print("Nearest number:", nearest_number)


########################################################################

#Q3
# arr=np.random.randint(1,101,size=(5,5))
# print("Array:", arr)

# sorted_arr = np.sort(arr, axis=0)
# print("Sorted Array:\n",sorted_arr)
# print("second largest number : ",sorted_arr[-2, :])
########################################################################

#Q4

# arr=np.random.randint(1,101,size=(6,4))
# print("Array:", arr)

# sum=np.sum(arr, axis=1)
# print("Sum of each row:", sum)

# for index, value in enumerate(sum):
#     if(value%2==0):
#         print("Row",index,"is Even")
#     else:
#         print("Row",index,"is Odd")

########################################################################

#Q5
# arr = np.random.randint(1, 51, size=30)
# print(arr)

# # for i in range(len(arr)):
# #     if arr[i] % 3 == 0 or arr[i] % 5 == 0: // ممكن الطريقه با فور 
# #         arr[i] = -1

# arr[(arr % 3 == 0) | (arr % 5 == 0)] = -1 //او البوكس اندكسينج

# print(arr)



########################################################################

#Q6

# arr=np.random.randint(1,100,size=(3,3))
# print("\n",arr)

# mean_Number=np.mean(arr,axis=1,keepdims=True)
# print("\n",mean_Number)

# mean_m = arr - mean_Number
# print("\n",mean_m)


