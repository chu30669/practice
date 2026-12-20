import math
import re
from functools import lru_cache


# 01
def func901(f0,f1,num):
    if num <= 0:
        return None
    @lru_cache(None)
    def f(n):
        if n==0:
            return f0
        elif n==1:
            return f1
        else:
            return f(n-1)+f(n-2)
    return f(num)


# 02
def func902(lst,x):
    bigger=[]
    smaller=[]
    for i in lst:
        if i>=x:
            bigger.append(i)
        if i<x:
            smaller.append(i)
    bigger.extend(smaller)
    return bigger

# 03
def func903(n):
    def is_half_prime(num):
        count=0
        if math.sqrt(num)==int(math.sqrt(num)):
            return False
        for i in range(1,int(math.sqrt(num)+1)):
            if num%i==0:
                count+=1
        if count==2:
            return True
        return False
    res=0
    for i in range(10,n+1):
        if is_half_prime(i):
            res+=i
    return res

# 04
def func904(lst):
    count=[]
    for i in lst:
        count.append(len(str(abs(i))))
    lst0=list(zip(lst,count))
    lst0=sorted(lst0,key=lambda x:-x[1])
    res=[list(x) for x in zip(*lst0)]
    return res[0]

# 05
def func905(lst):
    lst.sort(key=lambda x:(-int(str(abs(x))[0]),x))
    return lst

# 06
def func906(n):    
    def count5(num):
        count=0
        while True:
            if num%5==0:
                count+=1
            else:
                break
            num/=5
        return count
    res=0
    for i in range(1,n+1):
        if i%5==0:
            res+=count5(i)
    return res

# 07
def func907(lst):
    def summarize(num):
        res=0
        for i in str(num):
            res+=int(i)
        return res

    ji=[]
    ou=[]
    for i in lst:
        if i%2==0:
            ou.append(i)
        else:
            ji.append(i)
    ji.sort(key=lambda x:(summarize(x),-x))
    ou.sort(key=lambda x:(summarize(x),-x))
    ji.extend(ou)
    return ji

# 08
def func908(lst):
    maximum=0
    res=[]
    for i in lst:
        if bin(i).count('1')>maximum:
            maximum=bin(i).count('1')
    for j in lst:
        if bin(j).count('1')==maximum:
            res.append(j)
    res.sort(reverse=True)
    return res

# 09
def func909(tp,num):
    def summarize(num):
        res=0
        for i in str(num):
            res+=int(i)
        return res
    bigger=[]
    smaller=[]
    for i in list(tp):
        if summarize(i)>=num:
            bigger.append(i)
        if summarize(i)<num:
            smaller.append(i)
    bigger.sort(reverse=True)
    smaller.sort()
    bigger.extend(smaller)
    return tuple(bigger)

# 10
def func910(tp):
    s=''.join(map(str,tp))
    maximum=0
    res=[]
    for ch in s:
        if s.count(ch)>maximum:
            maximum=s.count(ch)
    for ch in s:
        if s.count(ch)==maximum and int(ch) not in res:
            res.append(int(ch))
    res.sort()
    return tuple(res)

# 11
def func911(tp):
    def count(num):
        cnt=0
        for i in range(1,num+1):
            if num%i==0:
                cnt+=1
        return cnt
    numbers=[]
    for i in tp:
        if count(i) not in numbers:
            numbers.append(count(i))
    dic=dict(zip(numbers,[-1]*len(numbers)))
    lst=list(tp)
    lst.sort(key=lambda x:(count(x),x))
    prev=lst[0]
    tmp=[prev]
    for j in lst[1::]:
        if count(j)==count(prev):
            tmp.append(j)
        else:
            dic[count(prev)]=tmp
            tmp=[j]
        prev=j
    dic[count(prev)]=tmp
    res=list(zip(list(dic),list(dic.values())))
    res.sort(key=lambda x:-x[0])
    return tuple(res)

# 12
def func912(dicLesson):    
    lst0=list(zip(list(dicLesson),list(dicLesson.values())))
    lst=[]
    for i in lst0:
        lst.append((i[0],max(i[1])))
    res=dict(lst)
    return res
# 13
def func913(dicStudent):
    lst_numbers=list(dicStudent)
    lst_values=list(dicStudent.values())
    lst=[i for i in zip(*lst_values)]
    tmp=[]
    for i in range(4):
        tmp.append(max(lst[i]))
    res2=[]
    for j in range(4):
        res1 = []
        for k in range(len(lst_numbers)):
            if lst[j][k]==tmp[j]:
                res1.append(lst_numbers[k])
        res2.append(res1)
    for l in res2:
        l.sort()
    fin=tuple(zip(tmp,res2))
    return fin



# 14
def func914(lst):    
    tmp=lst[0]
    for i in lst[1:]:
        tmp=tmp&i
    res=sorted(list(tmp))
    return tuple(res)

# 15
def func915(lst):
    dic={}
    for i in lst:
        tmp=list(i)
        for j in range(len(i)):
            dic[tmp[j]]=dic.get(tmp[j],0)+1
    return dic

# 16
def func916(dicGroups, studentID):
    res=[]
    for item in dicGroups:
        if studentID in dicGroups[item]:
            res.append(item)
    res.sort()
    return tuple(res)

# 17
def func917(s,n,m):
    s1=s[:n]
    s2=s[n:m+1]
    s3=s[m+1:]
    res=s1+s2[::-1]+s3
    return res

# 18
def func918(s,s1):
    tmp=s.partition(s1)
    res=tmp[0].upper()+tmp[1]+tmp[2].lower()
    return res

# 19
def func919(s):    
    res=list(map(int,re.findall(r'\d+',s)))
    res.sort(reverse=True)
    return tuple(res)

# 20
def func920(s):
    num=''.join(re.findall(r"\d+",s))
    low=''.join(re.findall(r"[a-z]+",s))
    up=''.join(re.findall(r"[A-Z]+",s))
    if len(low)>len(up):
        res=up+num+low
    else:
        res=low+num+up
    return res

if __name__=="__main__":
    print(func901(7, 4, 16 ))
    print(func902([],20))
    print(func903(30))
    print(func904([0,10,101,1001,-10001]))
    print(func905([831, -100, 785, 205, 240, 363, 210,262,272, 0]))
    print(func906(9))
    print(func907([627, 517, 990, 26, 275, 704, 148, 998, 371] ))
    print(func908([750, 146, 177, 354, 378, 260, 130, 71, 105, 368, 435, 950] ))
    print(func909((7107, 8186, 1163, 3664, 2034, 6669, 5683, 4760) , 21))
    print(func910((6557, 1086, 1301, 5024, 8736, 4244, 2047, 8293) ))
    print(func911((1534, 1691, 6356, 435, 2129, 2087, 7143, 2786, 5491, 5013) ))
    print(func912({1006: (77, 77, 90, 95, 75, 84, 91, 78, 91, 77),
                   1000: (96, 93, 87, 84, 99, 90, 88, 85, 85, 97),
                   1001: (87, 82, 92, 89, 95, 87, 74, 71, 86, 79)}))
    print(func913({1035: (99, 98, 92, 79), 1031: (70, 93, 84, 71), 1019: (74, 82, 74, 95), 1040: (86, 77, 90, 90), 1039: (80, 82, 73, 76), 1016: (99, 86, 86, 100), 1025: (71, 77, 80, 77), 1009: (74, 84, 83, 87), 1036: (74, 88, 74, 94), 1004: (85, 78, 90, 100)}))
    print(func914([{1000, 1001, 1002, 1004, 1005}, {1001, 1003, 1004, 1005}, {1000, 1001, 1002, 1004, 1005}, {1001, 1002, 1003, 1004, 1005}, {1000, 1001, 1002, 1003, 1005}, {1001, 1002, 1003, 1004, 1005}, {1000, 1001, 1002, 1004, 1005}, {1001, 1002, 1003}]))
    print(func915([{1009, 1004, 1005, 1007}, {1009, 1002}, {1008, 1010, 1003, 1006}, {1000, 1002, 1003}, {1000, 1002, 1004, 1007, 1008, 1009}, {1002, 1004, 1007}, {1001, 1010, 1002, 1006}, {1000, 1002, 1003, 1005}]))
    print(func916({1008: [37, 19, 1, 13, 3, 39], 1006: [12, 26, 37, 30, 10, 21], 1001: [12, 36, 15]} , 12))
    print(func917('abcdefgh', 5 , 7))
    print(func918('abcdefGHJ','GHJ'))
    print(func919('ab12C345567dEFt'))
    print(func920('123abs213b281YGJS'))