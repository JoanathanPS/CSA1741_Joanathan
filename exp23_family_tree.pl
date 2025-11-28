parent(john, bob).
parent(bob, ann).
male(john). male(bob). female(ann).

father(X, Y) :- parent(X, Y), male(X).
grandparent(X, Y) :- parent(X, Z), parent(Z, Y).
