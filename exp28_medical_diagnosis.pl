symptom(john, fever).
symptom(jane, headache).

disease(flu) :- symptom(P, fever).
disease(migraine) :- symptom(P, headache).

diagnose(P, D) :- symptom(P, S), disease(D).
