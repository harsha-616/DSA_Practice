//Medium Range Questions

def power_operator(a,b):
    return a**b

def power_loop(a,b):
    result=1
    for _ in range(abs(b)):
        result*=a
    if b<0:
        return 1/result
    return result

def largest_of_three(a,b,c):
    return max(a,b,c)

def is_palindrome_number(n):
    s=str(n)
    return s==s[::-1]

def is_perfect_number(n):
    if n<=1:
        return False
    s=1
    i=2
    while i*i<=n:
        if n%i==0:
            s+=i
            if i!=n//i:
                s+=n//i
        i+=1
    return s==n

def is_valid_triangle(a,b,c):
    return a>0 and b>0 and c>0 and a+b>c and a+c>b and b+c>a

def quadratic_roots(a,b,c):
    import math
    d=b*b-4*a*c
    if d<0:
        return None
    r1=(-b+math.sqrt(d))/(2*a)
    r2=(-b-math.sqrt(d))/(2*a)
    return (r1,r2)

def triangle_type(a,b,c):
    if a==b==c:
        return 'equilateral'
    if a==b or b==c or a==c:
        return 'isosceles'
    return 'scalene'

def factorial(n):
    if n<0:
        return None
    res=1
    for i in range(2,n+1):
        res*=i
    return res

def is_prime(n):
    if n<=1:
        return False
    if n<=3:
        return True
    if n%2==0:
        return False
    i=3
    while i*i<=n:
        if n%i==0:
            return False
        i+=2
    return True

def primes_upto_n(n):
    if n<2:
        return []
    sieve=[True]*(n+1)
    sieve[0]=sieve[1]=False
    p=2
    while p*p<=n:
        if sieve[p]:
            for i in range(p*p,n+1,p):
                sieve[i]=False
        p+=1
    return [i for i,prime in enumerate(sieve) if prime]

def fibonacci_terms(n):
    if n<=0:
        return []
    if n==1:
        return [0]
    seq=[0,1]
    while len(seq)<n:
        seq.append(seq[-1]+seq[-2])
    return seq[:n]

def sum_of_digits(n):
    n=abs(n)
    s=0
    while n>0:
        s+=n%10
        n//=10
    return s

def reverse_number(n):
    sign=-1 if n<0 else 1
    n=abs(n)
    r=0
    while n>0:
        r=r*10+n%10
        n//=10
    return sign*r

def is_armstrong(n):
    s=str(abs(n))
    power=len(s)
    total=sum(int(ch)**power for ch in s)
    return total==abs(n)

def gcd(a,b):
    a, b = abs(a), abs(b)
    while b:
        a,b=b,a%b
    return a

def lcm(a,b):
    if a==0 or b==0:
        return 0
    return abs(a*b)//gcd(a,b)

def char_count(s):
    from collections import Counter
    return dict(Counter(s))

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class SinglyLinkedList:
    def __init__(self):
        self.head=None
    def create_from_list(self,arr):
        self.head=None
        tail=None
        for x in arr:
            node=Node(x)
            if not self.head:
                self.head=node
                tail=node
            else:
                tail.next=node
                tail=node
    def display(self):
        res=[]
        curr=self.head
        while curr:
            res.append(curr.data)
            curr=curr.next
        return res
    def insert_begin(self,value):
        node=Node(value)
        node.next=self.head
        self.head=node
    def insert_end(self,value):
        node=Node(value)
        if not self.head:
            self.head=node
            return
        curr=self.head
        while curr.next:
            curr=curr.next
        curr.next=node
    def insert_at_pos(self,pos,value):
        if pos<=0:
            self.insert_begin(value)
            return
        node=Node(value)
        curr=self.head
        i=0
        prev=None
        while curr and i<pos:
            prev=curr
            curr=curr.next
            i+=1
        if prev is None:
            node.next=self.head
            self.head=node
        else:
            prev.next=node
            node.next=curr
    def delete_by_value(self,value):
        curr=self.head
        prev=None
        while curr:
            if curr.data==value:
                if prev:
                    prev.next=curr.next
                else:
                    self.head=curr.next
                return True
            prev=curr
            curr=curr.next
        return False
    def count_nodes(self):
        c=0
        curr=self.head
        while curr:
            c+=1
            curr=curr.next
        return c
    def search(self,value):
        idx=0
        curr=self.head
        while curr:
            if curr.data==value:
                return idx
            curr=curr.next
            idx+=1
        return -1

class ArrayStack:
    def __init__(self):
        self.arr=[]
    def push(self,x):
        self.arr.append(x)
    def pop(self):
        if not self.arr:
            return None
        return self.arr.pop()
    def peek(self):
        if not self.arr:
            return None
        return self.arr[-1]
    def is_empty(self):
        return len(self.arr)==0

class ArrayQueue:
    def __init__(self):
        self.arr=[]
    def enqueue(self,x):
        self.arr.append(x)
    def dequeue(self):
        if not self.arr:
            return None
        return self.arr.pop(0)
    def is_empty(self):
        return len(self.arr)==0

class LinkedStack:
    def __init__(self):
        self.head=None
    def push(self,x):
        node=Node(x)
        node.next=self.head
        self.head=node
    def pop(self):
        if not self.head:
            return None
        v=self.head.data
        self.head=self.head.next
        return v
    def peek(self):
        return None if not self.head else self.head.data
    def is_empty(self):
        return self.head is None

class LinkedQueue:
    def __init__(self):
        self.head=None
        self.tail=None
    def enqueue(self,x):
        node=Node(x)
        if not self.tail:
            self.head=node
            self.tail=node
        else:
            self.tail.next=node
            self.tail=node
    def dequeue(self):
        if not self.head:
            return None
        v=self.head.data
        self.head=self.head.next
        if not self.head:
            self.tail=None
        return v
    def is_empty(self):
        return self.head is None

if __name__=="__main__":
    pass

