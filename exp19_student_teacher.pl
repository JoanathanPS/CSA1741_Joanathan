student(john, cs101).
student(jane, cs102).
teacher(smith, cs101).
teacher(jones, cs102).

teaches(T, S) :- teacher(T, Sub), student(S, Sub).
