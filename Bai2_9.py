print("Sinh vien: Duong Xuan Quang")
print("Ma so SV : 245752021610112")
print("###########################")
#################################
s = input("Enter a string: ")
d = {}

for ch in s:
    d[ch] = s.count(ch)

print(d)
