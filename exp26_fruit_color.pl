color(apple, red).
color(banana, yellow).
color(grape, purple).

find(C) :- color(F, C), write(F), nl, fail.
find(_).
