can_fly(sparrow).
can_fly(eagle).
check(X) :- can_fly(X), write('Can fly'), nl.
check(X) :- \+ can_fly(X), write('Cannot fly'), nl.
