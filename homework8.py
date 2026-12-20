import re

def func801(str1):
    return bool(re.fullmatch(r"\d{17}[0-9Xx]",str1))

def func802(str1):
    pattern=r"(?<![0-9a-zA-Z_+.])(?<!0[xob])[+\-]?\d+(?![0-9a-zA-Z_+.])"
    return re.findall(pattern,str1)

def func803(phoneNum):
    if bool(re.fullmatch(r"0\d{2}-\d{8}$",phoneNum)) or bool(re.fullmatch(r"0\d{3}-\d{7}$",phoneNum)):
        return True
    else:
        return False

def func804(phoneNum):
    if bool(re.fullmatch(r"1\d{10}$",phoneNum)):
        return 1
    elif bool(re.fullmatch(r"0\d{2}-\d{8}$",phoneNum)) or bool(re.fullmatch(r"0\d{3}-\d{7}$",phoneNum)):
        return 2
    elif phoneNum in ["110","120","119"]:
        return 3
    else:
        return 0

def func805(str1):
    pattern=r"(\d{4})-(\d{2})-(\d{2})"
    ans=re.sub(pattern,r"\1年\2月\3日",str1)
    return ans

if __name__=="__main__":
    print(func801("32102620080808251x"))
    print(func802("27 -123 a45 67h 6+7 375"))
    print(func803("1512-1234567"))
    print(func804("18638726028"))
    print(func805("昨天是2024-10-02，今天是2024-10-03"))
    print(bool(1==2))