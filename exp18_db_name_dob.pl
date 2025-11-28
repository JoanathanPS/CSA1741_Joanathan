person(john, '1990-05-15').
person(jane, '1992-08-20').
get_dob(N, D) :- person(N, D).
