#產生6位數密碼

with open("6位數.txt", "w") as f:
    for i in range(1000000):
        f.write(f"{i:06d}\n")

print("六位數字典產生完成：6digit.txt")
