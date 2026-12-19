import turtle

screen = turtle.Screen()

screen.title("India States Game")
screen.setup(height=518,width=422)
screen.bgcolor("black")
image = "india.gif"
screen.addshape(image)
turtle.shape(image)

"""this is for to know coordinate """

def get_mouse_click_coor(x, y):
    print(x, y)

turtle.onscreenclick(get_mouse_click_coor)

turtle.mainloop()