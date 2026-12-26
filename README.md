# Numerical Methods

Methods from my Numerical Analysis course at CCNY, written in Python and tested on two real problems.

## Root finding

Code and write-up: [root_finding/](root_finding/)

Five methods: bisection, false position, Newton, secant and Müller. Each one solves:

1. **Beam deflection:** find the point where a loaded beam bends the most.
2. **Kepler's equation:** find where a body is on its orbit at a given time (E − e·sin E = M, with e = 0.65 and M = 1.25).

For every method the program prints each iteration, its error, and the ratio that shows the order of convergence, so the results can be compared with theory. The [write-up](root_finding/README.md) explains how each method did on each problem and picks the best one.

## Run it

    cd root_finding
    python3 main.py

It needs only Python's built-in math module.
