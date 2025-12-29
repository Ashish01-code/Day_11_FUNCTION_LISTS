#!/usr/bin/env python
# coding: utf-8

# In[3]:


#Q1. Function to check EVEN or ODD
def find(nums):
    if nums%2==0:
        return "EVEN"
    else:
        return "ODD"

num=int(input("ENTER A NUMBER"))
print("THE NUMBER IS ",find(num))


# In[6]:


#Function to find factorial of a number
def find(nums):
    fact=1
    for i in range(1,nums+1):
        fact=fact*i
    return fact
num=int(input("ENTER A NUMBER"))
print("THE FACTORIAL IS: ",find(num))


# In[7]:


#Function to find factorial of a number
def find(n):
    if n==0 or n==1:
        return 1
    else:
        return n*find(n-1)
num=int(input("ENTER A NUMBER"))
print("THE FACTORIAL IS: ",find(num))


# In[11]:


#Function to find factorial of a number
def find(n):
   fact=1
   for i in range(1,n+1):
       print(i,end="")
       if i<n:
           print(" * ",end="")
       fact=fact*i
   print(" = ",fact)
num=int(input("ENTER A NUMBER"))
find(num)


# In[22]:


#Function to check PRIME number
def prime(n):
     if n<=1:
         return "NOT A PRIME"
     for i in range(2,n):
        if n%i==0:
           return "NOT A PRIME"
     else:
        return "PRIME"
num=int(input("ENTER A NUMBER"))
print("THE NUMBER",num,prime(num))


# In[39]:


#Menu-driven program using functions
def add_numbers(lst):
    nums=int(input("ENTER THE LIMIT OF ELEMENTS TO ADD: "))
    print("ENTER THE ELEMENTS")
    for i in range(nums):
         num=int(input())
         lst.append(num)
         print(num,"is added to list.")
def display_list(lst):
    if len(lst)>0:
        print("LIST IS:",lst)
    else:
        print("THE LIST IS EMPTY")
def max_min(lst):
     if len(lst)>0:
        print("MAX:",max(lst),
              "\nMIN:",min(lst))
     else:
        print("THE LIST IS EMPTY")
def sums_avg(lst):
    if len(lst)>0:
      print("SUM IS :",sum(lst))
      print("AVERAGE IS:",float(sum(lst))/len(lst))
    else:
        print("THE LIST IS EMPTY")
num=[]
while True:
     print("\n.....MENU")
     print("1.  ADD ELEMENTS")
     print("2.  DISPLAY LIST")
     print("3.  FIND MAX AND MIN")
     print("4.  FIND SUM AND AVERAGE")
     print("5.  EXIT")
     choice=int(input("CHOOSE AN OPERATION: "))
     if choice==1:
         add_numbers(num)
     elif choice==2:
         display_list(num)
     elif choice==3:
         max_min(num)
     elif choice==4:
         sums_avg(num)
     elif choice==5:
         print("EXITING....")
         break
     else:
         print("CHOOSE BETWEEN 1-5")


# In[ ]:





# In[ ]:




