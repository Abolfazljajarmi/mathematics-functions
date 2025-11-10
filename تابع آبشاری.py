import math
#this program is desinged by Abolfazl Jajarmi 
# این برنامه می تواند مقدار تابع f را به ازای مقادیر حقیقی x وارد کند
# برای اجرای برنامه Ctrl+F5 را وارد کنید

print(" f(x)=|x-3|-|x-1|")
x=float(input("Meqdar x  (adad hagHighi)= "))

fx=abs(x-3)-abs(x-1)
tfx=round(fx,2)

if x>=1 and x<=3 :
    print("*dar baze x=[1,3] f(x)=-2x+4")
elif x>3 :
    print("*tabe dar baze x>3 sabet va brabar ba 4 ast") 
elif x<1 :
    print("*tabe dar baze x<1 sabet va brabar ba -4 ast") 


print(f"x={x} ->  f(x)={tfx}")


   
    

print("(baraye shoro mojadad  Ctrl+F5 ra vared konid)")