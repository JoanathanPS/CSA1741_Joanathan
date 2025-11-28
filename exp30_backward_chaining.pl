fact(a). fact(b).
rule(c, [a, b]).

backward(G) :- fact(G), write('Fact: '), write(G), nl.
backward(G) :- rule(G, P), check(P).

check([]).
check([H|T]) :- backward(H), check(T).
