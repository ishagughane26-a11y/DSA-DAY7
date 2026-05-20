#RECURSSION
#factorial solution
# def factorial(num):
#     if num <=1:
#         return 1
#     return num * factorial(num-1)
    
# print(factorial(4))


#CAPITALLIZEFIRST SOLUTION USING RECURSSION

# def capitallizeFirst(arr):
#     result=[]
#     if len(arr)==0:
#         return result
    
#     result.append(arr[0][0].upper() + arr[0][1:])
#     return result + capitallizeFirst(arr[1:])

# print(capitallizeFirst(['car','taco','apple']))

#
# def power(base,exponent):
#     if exponent ==0:
#         return 1
#     return base * power(base,exponent-1)

# print(power(2,0))
# print(power(2,2))
# print(power(2,4))

#2*power(2,1)
#2*power(2,0)
#2*2*1

#product of array using recurssion

# def productofArray(arr):
#     if len(arr)==0:
#         return 1
#     return arr[0] * productofArray(arr[1:])

# print(productofArray([1,2,3]))   #6
# print(productofArray([1,2,3,10])) #60

# def reverse(string):
#     if len(string) <=1:
#         return string
#     return string[len(string) -1] + reverse(string[0:len(string)-1])

# print(reverse('python'))
# print(reverse('appailreas'))


#
# def recursiverange(num):
#     if num <=0:
#         return 0
#     return num + recursiverange(num - 1)

# print(recursiverange(6))

# def ispallindrome(string):
#     if len(string)==0:
#         return True
#     if string[0] != string[len(string)-1]:
#         return False
#     return ispallindrome(string[1:-1])

# print(ispallindrome('awesome'))
# #print(ispallindrome('foobar'))
# print(ispallindrome('tacocat'))


#
# def someRecurssive(arr,cb):
#     if len(arr) ==0:
#         return False
#     if not(cb(arr[0])):
#         return someRecurssive(arr[1:],cb)
#     return True

# def isodd(num):
#     if num%2==0:
#         return False
#     else:
#         return True
# print(someRecurssive([1,2,3,4], isodd))
# print(someRecurssive([4,6,8,9], isodd))
# print(someRecurssive([4,6,8], isodd))



