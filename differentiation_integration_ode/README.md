# Differentiation, Integration and ODE

Here I compare numerical methods of different orders on three problems and check if the errors match the theory. All the code is in `main.py`.

## Integration: how many n does each rule need?

**Problem:** the integral of 1/(x+4) from 0 to 2. The exact answer is ln(3/2) = 0.405465108.

I increased n by 2 each time and stopped when the relative error got below 0.00001. This is the strongest result here:

| Rule | Order | n needed |
|---|---|---|
| Left rule | O(h) | 20554 |
| Trapezoid | O(h²) | 54 |
| Simpson | O(h⁴) | 6 |

**Left rule:** it splits the area into rectangles and takes the height from the left side of each one. It works, but it needs 20554 rectangles, which is a lot for such a simple function.

**Trapezoid rule:** it connects the left and right sides with a line. Just 54 pieces, a huge improvement for almost the same code.

**Simpson rule:** the best, only 6 pieces. It needs an even n, that's why I checked only even n for all three rules.

All three rules use about one function evaluation per piece, so the left rule does more than 3000 times more work than Simpson for the same accuracy.

## Differentiation: the slopes

**Problem:** f(x) = (x² + 5)eˣ at x = 1. The exact derivative is 8e = 21.7462546. I used h = 1, 0.5, 0.1, 0.05 and 0.01.

![Error vs h for the three difference formulas](Figure_1.png)

Both axes are logarithmic, so the slope of each line is the order of the method.

| Method | Slope in theory | Slope from h = 0.05 to 0.01 | Error at h = 0.01 |
|---|---|---|---|
| Forward difference | 1 | 1.01 | 0.164 |
| Central difference | 2 | 2.00 | 0.000815 |
| Five-point midpoint | 4 | 4.00 | 0.0000000326 |

The slopes match the theory. At big h they are a bit off, for example forward difference has 1.42 between h = 1 and h = 0.5, because the higher order terms of the error still matter there.

**Forward difference:** the worst of the three. If h gets 10 times smaller, the error gets only about 10 times smaller.

**Central difference:** way better, and it also uses only two points.

**Five-point midpoint:** the most accurate. It needs four function evaluations instead of two, but the improvement is worth it.

## ODE: Euler and second order Taylor

**Problem:** y' = te³ᵗ − 2y, y(0) = 0, with h = 0.1.

![Exact solution, Euler and Taylor with h = 0.1](Figure_2.png)

| | y(2) | Error at t = 2 | Relative error at t = 10 |
|---|---|---|---|
| Exact | 145.24 | | |
| Forward Euler, O(h) | 128.73 | 16.51 | 9.5% |
| Second order Taylor, O(h²) | 143.33 | 1.90 | 1.0% |

**Forward Euler:** it follows the tangent line on each step. The solution grows very fast and curves up, so Euler always stays below it.

**Second order Taylor:** it adds the second derivative, so it follows the curve much better. Its error is about 9 times smaller than Euler's. The downside is that I had to derive y'' by hand.

The absolute errors at t = 10 look scary, about 2·10¹² for Euler and 2·10¹¹ for Taylor, but the solution itself is about 2·10¹³ there. That's why I put the relative error in the table.

---

**Potential for improvement:** I would run Euler and Taylor with several values of h and plot the error, to check their slopes the same way I did for the derivatives.
