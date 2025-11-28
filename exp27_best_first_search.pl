edge(a, b, 3). edge(a, c, 5). edge(b, d, 2).
h(a, 10). h(b, 8). h(c, 7). h(d, 0).

best_fs(Start, Goal, Path) :- solve([[Start]], Goal, Path).
solve([[Goal|Path]|_], Goal, [Goal|Path]).
solve([Path|Paths], Goal, Final) :-
    extend(Path, New), append(Paths, New, Q),
    sort_q(Q, Sorted), solve(Sorted, Goal, Final).

extend([N|P], New) :- findall([M,N|P], (edge(N,M,_), \+ member(M,[N|P])), New).
sort_q(Q, S) :- predsort(cmp, Q, S).
cmp(O, [N1|_], [N2|_]) :- h(N1, H1), h(N2, H2), compare(O, H1, H2).
