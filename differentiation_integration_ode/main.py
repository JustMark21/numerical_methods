# I Part
import matplotlib.pyplot as plt

#f(x) = (x^2 + 5)(e^x)
e = 2.71828182846
def f(x): 
    f = ((x**2) +5)*e**x
    return f

#a) forward difference f'(x_0) = [f(x_0 + tiny_change) - f(x_0)] / tiny_change  
# it is the slope between x_0 and x_0+tiny_change
# the order is O(h) with the exact error is (tiny_change/2) * f"
def forward_diff(x_0, tiny_change):
    rise = f(x_0 + tiny_change) - f(x_0)
    run = tiny_change
    forward = rise/run
    return forward 

#b)central difference f'(x+0) = [f(x_0 + tiny_change) - f(x_0 - tiny_change)] / (2*tiny_change)
#the order is O(h^2)
def central_diff(x_0,tiny_change):
    rise = f(x_0 + tiny_change) - f(x_0 - tiny_change)
    run = 2*tiny_change
    central = rise/run
    return central

#c) five-point midpoint f'(x_0) = (f(x_0-2*change)-8*f(x0-change)+8*f(x_0+change)-f(x_0+2*change)) / (12*change)
#  the order is O(h^4) , middle weigths are -8,+8 and end points are 1 and -1
def five_point(x_0, tiny_change):
    rise = f(x_0-2*tiny_change) - 8*f(x_0-tiny_change) + 8*f(x_0+tiny_change) - f(x_0+2*tiny_change)
    run = 12*tiny_change
    five_point = rise/run
    return five_point

x_0 = 1
#real derivative: f'(x) = 2x*e^x + (x^2 + 5)e^x = (e^x)(x^2 + 2x + 5)
def derivative(x):
    derivative = (e**x)*(x**2 + 2*x + 5)
    return derivative

#f'(1) = (e^1)(1+2+5) = 8*e = 21.7462546277
real_derivative = derivative(x_0)

#tiny changes: [1, 0.5, 0.1, 0.05, 0.01]
tiny_changes = [1, 0.5, 0.1, 0.05, 0.01]

# errors from forward difference
forward_err = []
for delta in tiny_changes:
    forward = forward_diff(x_0, delta)
    err = abs(forward - real_derivative)
    forward_err.append(err)

# errors from central difference
central_err = []
for delta in tiny_changes:
    central = central_diff(x_0, delta)
    err = abs(central - real_derivative)
    central_err.append(err)

# errors from five-point difference
five_point_err = []
for delta in tiny_changes:
    five_pt = five_point(x_0, delta)
    err = abs(five_pt - real_derivative)
    five_point_err.append(err)

#check
print("====================DIFFERENCE======================")
print("real derivative: ",real_derivative)
print("forward error: ",forward_err[0])
print("central error", central_err[0])
print("five point error: ", five_point_err[0])

# Figure 1: absolute error for f'(1)
plt.plot(tiny_changes, forward_err, label = "forward")
plt.plot(tiny_changes, central_err, label = "central")
plt.plot(tiny_changes, five_point_err, label = "five point")
plt.title("error vs h")
plt.legend()
plt.xlabel("h")
plt.ylabel("error")
plt.xscale("log")
plt.yscale("log")
plt.show()

# Interpretation:
# If we derive forward difference, we would get the error (h/2!)*f"(x) which gives us the order O(h), it is the worst of three 
# since the error shrinks exactly as shrinks the size of the tiny change, therefore it has the biggest error on our graph and shrinks not as fast as other two.
# If we derive central difference, we would get the error (h^2/3!)*f"'(x) which gives us the order O(h^2) which is way better than the forward difference 
# since for a tiny tiny change we get tiny change that is squared making the error 10000 times smaller if the change gets only 100 times smaller
# If we derive Five-point midpoint, we would get the error (h^4/30)*f""'(x) which gives us the order O(h^4) which makes our error shrink very fast 
# comparing to forward and central differences. It is very accurate, but requires five data points which is not always available. 
# It also makes more calculations every iteration, though the such an improvement in accuracy usually worth it. 
# Because of such accuracy, we can afford bigger steps, for the same accuracy as methods with smaller order.
# Results on the graph show that the results have the error slope of 1, 2 and 4. showing that as the change gets smaller, the error shrinks,
#  and the five point error shrinks fastest, it matches the theory that we've done in class.

# II Part
#a) integral from 0 to 2 of dx/(x+4)  = ln(3/2)
def smallF(x):
    val = 1/(x+4)
    return val

# integral solved: ln(3/2)
integral_solved = 0.405465108108

# b) left rule = h*(f(x_0) + f(x_1) +...+ f(x_(n-1)))       
# we split the graph into rectangles and take the height of the left side of each rectangle and multiply it to the width h. then sum it all up to get the area
#The order of the error is O(h)                         
def left_rule(n):
    width = 2/n
    heigth = 0
    for i in range(n):
        heigth = heigth + smallF(i*width)
    area = heigth*width
    return area

def setup(n):
    width = 2/n
    heigth = smallF(0) + smallF(2)
    return width, heigth
#                                                                               
# c)trapezoid rule = (h/2)*(f(x_0) + 2*f(x_1) + ... + 2*f(x_(n-1)) + f(x_n))  <-- weigths inside are doubled  
# we split the graph into pieces and measure left and right sides and put the line through them to get the trapezoid and then sum up to get the area
# the order is O(h^2)                                                          
def trapezoid(n):
    width, heigth = setup(n)
    for i in range(1, n):
        x = i*width
        heigth = heigth + 2*smallF(x)
    area = (width / 2)*heigth
    return area

# d)simpson rule = (h/3)*(f(x_0) + 4*f(x_1) + 2*f(x_2) + 4*f(x_3) + ... + 4f(x_(n-1)) + f(x_n))   <-- the weigths in the middle are 4 for odd points and 2 for even points
#the order is O(h^4), which is the most accurate out of the three methods
def simpson(n):
    width, heigth = setup(n)
    for i in range(1, n):
        x = i*width
        if i % 2 == 0:
            heigth = heigth + 2*smallF(x)
        else: 
            heigth = heigth + 4*smallF(x)
    area = (width / 3)*heigth
    return area
#check
print("====================INTEGRATION======================")
print("left rule, input 8: ",left_rule(8))
print("trapezoid rule, input 8: ",trapezoid(8))
print("simpson rule, input 8: ",simpson(8))

# e) find n within 0.00001   
epsilon = 0.00001

#relative error: |real - method| / |real|    left pt
def left_rel_er(n):
    f = (abs(integral_solved - left_rule(n))) / (integral_solved)
    return f
# for all our loops here we are looking through all even n and stop once the error less than our given epsilon 0.00001 
n = 2
the_err = left_rel_er(n)
while epsilon <= the_err:
    n = n + 2
    the_err = left_rel_er(n)
# left n = 20554
print(" n for the left rule: ", n)

#relative error: |real - method| / |real|   trapezoid
def trapezoid_rel_er(n):
    f = (abs(integral_solved - trapezoid(n))) / (integral_solved)
    return f

n = 2
the_err = trapezoid_rel_er(n)
while epsilon <= the_err:
    n =  n + 2
    the_err = trapezoid_rel_er(n)
# trapezoid n = 54
print(" n for the trapezoid rule: ", n)

#relative error: |real - method| / |real|    simpson
def simpson_rel_er(n):
    f = (abs(integral_solved - simpson(n))) / (integral_solved)
    return f

n = 2
the_err = simpson_rel_er(n)
while epsilon <= the_err:
    n = n + 2
    the_err = simpson_rel_er(n)
#simpson n = 6
print(" n for the simpson rule: ", n)

#III Part
# y'(t) = f(t,y) = t*e^(3t) - 2y(t),    y(0) = 0
def f(t,y):
    f = t*(e**(3*t)) - (2*y)
    return f

#a) forward euler: w_(i+1) = w_i + h*f(t,y) --> w_(i+1) = w_i + h*(t*e^(3t) - 2y(t)) , the order O(h)
def f_iterate(n,h,pts,t,w):
    for i in range(n):
        w = w+h*f(t,w)
        t = h*(i+1)
        pts[t] = w
    return pts

def forward_er(n, h, w_0, f):
    pts = {}
    t = 0
    w = w_0
    pts[t] = w
    f_iterate(n,h,pts,t,w)
    return pts

#second order Taylor
# b)w_(i+1) = w_i + h*((t_i)*e^(3t_i) - 2w_i) + ((h^2)/2)*((1+t_i)e^(3*t_i) + 4*w_i),    w_i = y, f(t,y) = y'
# y" = f'(t,y) = e^(3t) + 3*t*e^(3t) - [2*(t*e^(3t) - 2y)] = e^(3t) *(1+t) +4y
# it is more accurate because it is not linear and has order O(h^2)

def f_der(t,y):
    derivative = (e**(3*t))*(1+t) + 4*y
    return derivative

def t_iterate(n,h,pts,t,w):
    for i in range(n):
        w = w+h*f(t,w) + ((h**2)/2) * f_der(t,w)
        t = h*(i+1)
        pts[t] = w

def sec_taylor(n,h,w_0,f,f_der):
    pts = {}
    t = 0
    w = w_0
    pts[t] = w
    t_iterate(n,h,pts,t,w)
    return pts

#c) implementation
# h = 0.1, t = 2
def real_func(t):
    real_func = ((1/5) * t*(e**(3*t))) - ((1/25)*(e**(3*t))) + (1/25)*(e**(-2*t))
    return real_func

print("=====================DIFFERENTIATION==========================")
print("forward euler: ",forward_er(4, 0.01, 0, f))
print("second taylor: ",sec_taylor(4, 0.01, 0, f, f_der))
print("real function: ",real_func(0.04))

def main(h = 0.1, w_0 = 0):
    forward_pts = forward_er(20, h, w_0, f)
    sec_taylor_pts = sec_taylor(20,h, w_0, f, f_der)
    t_list = []
    forward_list = []
    sec_taylor_list = []
    real_list = []
    for t in forward_pts:
        t_list.append(t)
        forward_list.append(forward_pts[t])
        sec_taylor_list.append(sec_taylor_pts[t])
        real_list.append(real_func(t))
    print("t, forward: ", t, forward_pts[t])
    print("t, second taylor: ", t, sec_taylor_pts[t])
    print("t, real function: ", t, real_func(t))
    # absolute error = |w(10) - y(10)|
    look_forward_pts = forward_er(100, h, w_0, f)
    look_taylor_pts = sec_taylor(100, h, w_0, f, f_der)
    look_real = real_func(10)
    print("euler error at 10: ", abs(look_forward_pts[10] - look_real))
    print("taylor error at 10: ", abs(look_taylor_pts[10] - look_real))

    #d) euler error = 1987659281935.375, taylor error = 207188808835.08594 taylor is approximately 10 times more accurate
    
    # Figure 2: real function, forward euler and second taylor visualized.
    plt.title("h = 0.1")
    plt.xlabel("t")
    plt.ylabel("y")
    plt.plot(t_list, real_list, label = "real")
    plt.plot(t_list, forward_list,label = "euler")
    plt.plot(t_list, sec_taylor_list, label = "taylor")
    plt.legend()
    plt.show()
main()
