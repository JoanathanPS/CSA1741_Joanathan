planet(mercury, rocky, 0.39).
planet(venus, rocky, 0.72).
planet(jupiter, gas, 5.20).

type(P, T) :- planet(P, T, _).
dist(P, D) :- planet(P, _, X), X > D.
