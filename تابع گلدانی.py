import math
#this program is desinged by Abolfazl Jajarmi 
# این برنامه می تواند مقدار تابع f را به ازای مقادیر حقیقی x وارد کند
# برای اجرای برنامه Ctrl+F5 را وارد کنید

print(" f(x)=|x-3|+|x-1|")
x=float(input("Meqdar x  (adad hagHighi)= "))

fx=abs(x-3)+abs(x-1)
tfx=round(fx,2)

if x>=1 and x<=3 :
    print("*Tabe dar baze x=[1,3] sabet va barabar ba 2 ast")
elif x>3 :
    print("*dar baze x>3 f(x)=2x-4 ast") 
elif x<1 :
    print(" *dar baze x<1 f(x)=-2x+4 ast")
   
print(f"x={x} ->  f(x)={tfx}")

print("(baraye shoro mojadad  Ctrl+F5 ra vared konid)")