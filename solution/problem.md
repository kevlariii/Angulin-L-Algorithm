Programming Assignment: Implementing the L Algorithm*
Course: Formal Methods / Machine Learning Theory
Difficulty: Intermediate
Time Estimate: 4-6 hours

Background
The L* (L-star) algorithm, introduced by Dana Angluin in 1987, is a fundamental algorithm for learning regular languages. It learns a minimal deterministic finite automaton (DFA) by asking two types of queries to a teacher:

Membership Query (MQ): "Is string w in the target language L?"
Equivalence Query (EQ): "Is hypothesis DFA H equivalent to the target language L?" If not, the teacher provides a counterexample.

The algorithm maintains an observation table with:

S: A prefix-closed set of strings (representing states)
E: A suffix-closed set of strings (used to distinguish states)
T: A table mapping (S ∪ S·Σ) × E to {0, 1}

The table must be closed and consistent before constructing a hypothesis DFA.

Your Task
Implement the core components of the L* algorithm in Python. You will complete a skeleton file lstar.py that contains:

is_closed(table, S, E, alphabet): Check if the observation table is closed
is_consistent(table, S, E, alphabet): Check if the observation table is consistent
close_table(table, S, E, alphabet, membership_query): Make the table closed by adding necessary strings to S
make_consistent(table, S, E, alphabet, membership_query): Make the table consistent by adding distinguishing suffixes to E
construct_dfa(table, S, E, alphabet): Build a DFA from a closed and consistent table


Specifications
Input:

table: Dictionary mapping strings to dictionaries (string → {suffix: 0/1})
S: Set of prefix strings
E: Set of suffix strings
alphabet: Set of characters (e.g., {'0', '1'})
membership_query: Function that takes a string and returns True/False

Output:

Functions should modify S, E, and table as needed
construct_dfa returns a tuple: (states, initial_state, accept_states, transitions)

states: set of state identifiers
initial_state: identifier for the starting state
accept_states: set of accepting state identifiers
transitions: dict mapping (state, symbol) → state




Constraints

The alphabet will contain at most 3 symbols
All strings in test cases will have length ≤ 20
Your implementation should handle edge cases (empty string, empty language, etc.)
Time complexity should be polynomial in the number of queries


Deliverables

Completed lstar.py file with all five functions implemented
Your code must pass the provided test suite


Evaluation
Your submission will be tested on multiple target languages including:

Languages with simple patterns (e.g., "strings ending in '1'")
Languages requiring complex state structures
Edge cases (empty language, all strings, single string)

Each test case is worth points based on correctness. Partial credit may be awarded.

Getting Started

Download lstar.py (skeleton file)
Download test_lstar.py (test suite)
Implement the required functions in lstar.py
Run tests: python test_lstar.py


Resources

Angluin, D. (1987). "Learning Regular Sets from Queries and Counterexamples"
The observation table must be closed and consistent before building a DFA
Think carefully about how to identify equivalent rows in the table


Good luck!

Would you like me to proceed with creating the skeleton file (lstar.py) and the test suite (test_lstar.py)?
