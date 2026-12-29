# Numerical Methods

Methods from my Numerical Analysis course at CCNY, written in Python.

## Root finding

Code and write-up: [root_finding/](root_finding/)

Five methods: bisection, false position, Newton, secant and Müller. Each one solves:

1. **Beam deflection:** find the point where a loaded beam bends the most.
2. **Kepler's equation:** find where a body is on its orbit at a given time (E − e·sin E = M, with e = 0.65 and M = 1.25).

For every method the program prints each iteration, its error, and the ratio that shows the order of convergence, so the results can be compared with theory. The [write-up](root_finding/README.md) explains how each method did on each problem and picks the best one.

## Differentiation, integration and ODE

Code and write-up: [differentiation_integration_ode/](differentiation_integration_ode/)

Difference formulas, integration rules, Euler and second order Taylor, compared by their order of error. For the same accuracy the left rule needed n = 20554, trapezoid 54 and Simpson only 6.

## Run it

    python3 root_finding/main.py
    python3 differentiation_integration_ode/main.py

The first one needs only Python's built-in math module. The second one also needs matplotlib (`pip install matplotlib`). Close the first plot window to continue.
