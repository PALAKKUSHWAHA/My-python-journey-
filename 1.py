# print(
# "Hello, World!"
# )

# a = int(input("value of a"))
# b = int(input("value of b"))
# print(a+b)

#type cast
# a = 5
# b="2"
# c= int(b)
# print(a+c)


#area
# a =int(input())
# b =int(input())
# area = 1/2 * a * b
# print(area)


# #prime no
# a = int(input(""))
# b = int(input(""))
# for num in range(a,b+1):
#     if num>1:
#             for i in range(2,num):
#                         if(num%i)==0:
#                                         break
#                                                     else:
#                                                                     print(num)
#                                                                                     print("is a prime number")
#                                                                                                     break
#                                                                                                         else:
#                                                                                                                 print(num)
#                                                                                                                         print("is not a prime number")  



#factorial
# n =int(input("Enter a number: "))
# factorial = 1
# for i in range(1,n+1):
#     factorial *= i
# print("The factorial of",n,"is",factorial)

# Fibonacci series
# n = int(input("Enter the number of terms: "))
# a, b = 0, 1
# count = 0
# while count < n:
#     print(a, end=' ')
#     a, b = b, a + b
#     count += 1
 

#Given a list of integers and a target, find two numbers that add up to the target.
nums = [2, 7, 11, 15]
target = 9

for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            print(i, j ,"are the indices", nums[i], "+", nums[j], "=", target)
            break

# leetcode solution

# def two_sum(nums, target):
#     num_dict = {}
#     for i, num in enumerate(nums):
#         complement = target - num
#         if complement in num_dict:
#             return (num_dict[complement], i)
#         num_dict[num] = i
#     return None