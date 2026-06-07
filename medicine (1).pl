:- dynamic patient/3.
:- dynamic medication/6.
%Facts about patients
patient(john, 50, hypothyroidism).
patient(alice, 60, hypothyroidism).
patient(ravi, 50, type2_diabetes).
patient(fatima, 60, type2_diabetes).
patient(mark, 50, hypertension).
patient(nora, 60, hypertension).
patient(sara, 50, ulcer).
patient(ahmed, 60, ulcer).
patient(kyle, 50, cholesterol).
patient(lina, 60, cholesterol).

% Rules for what medication each type of patient should take
medication(X, levothyroxine, 25, mcg, 1, day) :- patient(X, 50, hypothyroidism).
medication(X, levothyroxine, 50, mcg, 1, day) :- patient(X, 60, hypothyroidism).
medication(X, metformin, 500, mg, 2, day) :- patient(X, 50, type2_diabetes).
medication(X, metformin, 500, mg, 2, day) :- patient(X, 60, type2_diabetes).
medication(X, amlodipine_besylate, 5, mg, 1, day) :- patient(X, 50, hypertension).
medication(X, amlodipine_besylate, 5, mg, 1, day) :- patient(X, 60, hypertension).
medication(X, omeprazole, 20, mg, 1, day) :- patient(X, 50, ulcer).
medication(X, omeprazole, 20, mg, 1, day) :- patient(X, 60, ulcer).
medication(X, simvastatin, 10, mg, 1, day) :- patient(X, 50, cholesterol).
medication(X, simvastatin, 10, mg, 1, day) :- patient(X, 60, cholesterol).
