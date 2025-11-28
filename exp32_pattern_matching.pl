match([], []).
match([H|T1], [H|T2]) :- match(T1, T2).
match([_|T1], L2) :- match(T1, L2).
