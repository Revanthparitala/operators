Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#arthematic
a=4
b=6
a+b
10
print(a-b)
-2
print(a*b)
24
print(a//b)
0
print(a/b)
0.6666666666666666
print(a%b)
4
#assignment
a=10
b=20
(a+=b)
SyntaxError: invalid syntax
a
10
b=
SyntaxError: invalid syntax
b
20
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
30
a-=b
a
10
a*b
200
a*=b
a
200
a//=b
a
10
a/=b
a
0.5
a**=b
a
9.5367431640625e-07
a%=b
a
9.5367431640625e-07
a=30
b=60
a+=b
b
60
a-=b
b
60
a*=b
b
60
#comparision
a=9
b=10
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
#logical
a=5
b=10
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b>a
True
a!=b or b>a
True
a!b or b==a
SyntaxError: invalid syntax
a!b or a==b
SyntaxError: invalid syntax
a!=b or a==b
True
a==b or b==a
False
#identify
a=4
if type(a) is int;
SyntaxError: invalid syntax
if type(a) is int:
    print("it is int")

    
it is int
a=5.6
if type(a) is float:
    print("it is float")

    
it is float
a= revanth
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    a= revanth
NameError: name 'revanth' is not defined
>>> a="revanth"
>>> if type(a) is str
SyntaxError: expected ':'
>>> if type(a) is str:
...     print("it is str")
... 
...     
it is str
>>> #membership
>>> a=1,2,3,4,5,6,7,8,9
>>> if 9 in a:
...     print(a)
... 
...     
(1, 2, 3, 4, 5, 6, 7, 8, 9)
>>> if 9 not in a:
...     print (9)
... 
...     
>>> #bitwise
...     
>>> a=2
>>> b=6
>>> a&b
2
>>> bin(2)
'0b10'
>>> bin(a)
'0b10'
>>> bin(b)
'0b110'
>>> a=7
>>> b=9
>>> a^b
14
>>> a=1
>>> b=4
>>> a^b
5
