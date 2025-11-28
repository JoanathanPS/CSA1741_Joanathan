fact(a). fact(b).
rule(c, [a, b]).

forward :-
    rule(C, P), \+ fact(C), all_facts(P),
    assertz(fact(C)), write('Derived: '), write(C), nl, forward.
forward.

all_facts([]).
all_facts([H|T]) :- fact(H), all_facts(T).
