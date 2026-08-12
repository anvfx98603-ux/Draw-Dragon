import turtle

t=turtle.Turtle()
t.speed(0)
#Thân rồng
t.color("black","brown")
t.begin_fill()
t.forward(150)
t.left(90)
t.forward(50)
t.left(90)
t.forward(150)
t.left(90)
t.forward(50)
t.end_fill()
#Đuôi rồng
t.color("black","blue")
t.begin_fill()
t.penup()
t.backward(35)
t.pendown()
t.right(45)
t.forward(70)
t.right(45)
t.forward(12)
t.right(135)
t.forward(88)
t.end_fill()
#Chân 
t.color("black","red")
t.penup() 
t.goto(20,0)
t.setheading(0)
for i in range(4):
    t.pendown()
    t.color("black","red")
    t.begin_fill()
    for i in range(2):
      t.forward(15)
      t.right(90)
      t.forward(35)
      t.right(90)
    t.end_fill()
    t.penup()
    if i==1:
      t.forward(30)  
    else:
       t.forward(15)
#Cái Đầu
t.penup()
t.goto(120,50)
t.setheading(0)
t.color("black","#eaa9a1")
t.begin_fill()
t.pendown()
for i in range (4):
   t.forward(60)
   t.left(90)   
t.end_fill()
t.penup()
#Sừng 
t.goto (170,110)
t.pendown()
t.setheading(90)
t.left(90)
for i in range(2):
   t.color("black","black")
   t.begin_fill()
   for i in range(3):
    t.forward(22)
    t.right(120)
   t.forward(20)
   t.end_fill()
#mắt trái
t.penup()
t.goto(130,87)
t.setheading(0)
t.color("white")
t.begin_fill()
t.circle(6.5)
t.end_fill()
t.goto(130.5,87.5)
t.color("black")
t.begin_fill()
t.circle(4)
t.end_fill()
#mắt phải
t.penup()
t.goto(165,87)
t.setheading(0)
t.color("white")
t.begin_fill()
t.circle(6.5)
t.end_fill()
t.goto(165.5,87.5)
t.color("black")
t.begin_fill()
t.circle(4)
t.end_fill()
#gai  trên              lưng
for i in range(10):
   t.penup()
   t.goto(2+i*12,50)
   t.setheading(60)
   t.pendown()
   t.color("black","red")
   t.begin_fill()
   for g in range(3):
      t.forward(10)
      t.right(120)
   t.end_fill()

#gai đuôi
for i in range(6):
   t.penup()
   t.goto(-55+i*11,-8+i*11)
   t.setheading(225)
   t.pendown()
   t.color("black","orange")
   t.begin_fill()
   for a in range(3):
      t.forward(10)
      t.right(120)
   t.end_fill()
# cái phần lưng đuôi 
t.penup()
t.goto(-57,-9) 
t.pendown()
t.color("black","#092C7D")
t.begin_fill()
t.goto(-52,-18)
t.goto(-68,-30)
t.goto(-59,10)
t.end_fill()
 #Cái Miệng 
t.penup()
t.goto(142,65)
t.setheading(0)
t.pendown()
t.color("red")

t.begin_fill()
t.forward(10)

t.circle(5,18*10)
t.forward(10)

t.circle(5,90*2)

t.end_fill()



t.hideturtle()
turtle.mainloop()