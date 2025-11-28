diet(diabetes, 'No sugar').
diet(hypertension, 'Less salt').
suggest(D) :- diet(D, Advice), write(Advice), nl.
