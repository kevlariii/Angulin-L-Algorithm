"""
Suite de tests pour l'algorithme L*
Exécutez ce fichier pour tester votre implémentation: python test_lstar.py
"""

import sys
from lstar import is_closed, is_consistent, close_table, make_consistent, construct_dfa

# Couleurs pour l'affichage
GREEN = '\033[92m'
RED = '\033[91m'
BLUE = '\033[94m'
RESET = '\033[0m'
BOLD = '\033[1m'


def run_lstar_algorithm(membership_query, alphabet, max_iterations=100):
    """
    Implémente la boucle principale de L* en utilisant les fonctions des étudiants.
    """
    S = {''}
    E = {''}
    table = {}
    
    # Initialiser la table
    def fill_table_entry(word):
        if word not in table:
            table[word] = {}
        for e in E:
            table[word][e] = 1 if membership_query(word + e) else 0
    
    def fill_table():
        for s in S:
            fill_table_entry(s)
            for a in alphabet:
                fill_table_entry(s + a)
    
    fill_table()
    
    iterations = 0
    while iterations < max_iterations:
        iterations += 1
        
        # Rendre la table close et consistante
        changed = False
        
        while not is_closed(table, S, E, alphabet):
            old_S_size = len(S)
            close_table(table, S, E, alphabet, membership_query)
            if len(S) == old_S_size:
                raise Exception("close_table n'a pas modifié S alors que la table n'est pas close")
            fill_table()
            changed = True
        
        while not is_consistent(table, S, E, alphabet):
            old_E_size = len(E)
            make_consistent(table, S, E, alphabet, membership_query)
            if len(E) == old_E_size:
                raise Exception("make_consistent n'a pas modifié E alors que la table n'est pas consistante")
            fill_table()
            changed = True
        
        if not changed and iterations > 1:
            break
        
        # Construire l'hypothèse DFA
        states, initial_state, accept_states, transitions = construct_dfa(table, S, E, alphabet)
        
        # Simuler une requête d'équivalence (pour les tests, on vérifie sur un ensemble de mots)
        counterexample = None
        test_strings = generate_test_strings(alphabet, max_len=15)
        
        for test_str in test_strings:
            dfa_result = simulate_dfa(test_str, states, initial_state, accept_states, transitions, alphabet)
            expected = membership_query(test_str)
            if dfa_result != expected:
                counterexample = test_str
                break
        
        if counterexample is None:
            return states, initial_state, accept_states, transitions, True
        
        # Ajouter le contre-exemple et ses préfixes à S
        for i in range(len(counterexample) + 1):
            prefix = counterexample[:i]
            if prefix not in S:
                S.add(prefix)
        
        fill_table()
    
    return None, None, None, None, False


def simulate_dfa(word, states, initial_state, accept_states, transitions, alphabet):
    """
    Simule l'exécution d'un AFD sur un mot.
    """
    current_state = initial_state
    for symbol in word:
        if symbol not in alphabet:
            return False
        key = (current_state, symbol)
        if key not in transitions:
            return False
        current_state = transitions[key]
    return current_state in accept_states


def generate_test_strings(alphabet, max_len=10):
    """
    Génère un ensemble de mots de test.
    """
    strings = ['']
    for length in range(1, max_len + 1):
        for i in range(min(20, 2 ** length)):
            s = ''
            num = i
            for _ in range(length):
                s = list(alphabet)[num % len(alphabet)] + s
                num //= len(alphabet)
            if s not in strings:
                strings.append(s)
    return strings


# ===== TESTS UNITAIRES =====

def test_is_closed_simple():
    """Test 1: Vérification de is_closed sur une table simple"""
    print(f"\n{BOLD}Test 1: is_closed - table close{RESET}")
    
    S = {'', '0', '1'}
    E = {''}
    alphabet = {'0', '1'}
    table = {
        '': {'': 0},
        '0': {'': 0},
        '1': {'': 1},
        '00': {'': 0},
        '01': {'': 1},
        '10': {'': 0},
        '11': {'': 1}
    }
    
    result = is_closed(table, S, E, alphabet)
    expected = True
    
    if result == expected:
        print(f"  {GREEN}✓ PASS{RESET}: Table correctement identifiée comme close")
        return 1
    else:
        print(f"  {RED}✗ FAIL{RESET}: Attendu {expected}, obtenu {result}")
        return 0


def test_is_closed_not_closed():
    """Test 2: Vérification de is_closed sur une table non-close"""
    print(f"\n{BOLD}Test 2: is_closed - table non-close{RESET}")
    
    S = {'', '0'}
    E = {''}
    alphabet = {'0', '1'}
    table = {
        '': {'': 0},
        '0': {'': 1},
        '00': {'': 1},
        '01': {'': 0}  # Cette ligne n'a pas d'équivalent dans S
    }
    
    result = is_closed(table, S, E, alphabet)
    expected = False
    
    if result == expected:
        print(f"  {GREEN}✓ PASS{RESET}: Table correctement identifiée comme non-close")
        return 1
    else:
        print(f"  {RED}✗ FAIL{RESET}: Attendu {expected}, obtenu {result}")
        return 0


def test_is_consistent_simple():
    """Test 3: Vérification de is_consistent sur une table consistante"""
    print(f"\n{BOLD}Test 3: is_consistent - table consistante{RESET}")
    
    S = {'', '0', '1'}
    E = {''}
    alphabet = {'0', '1'}
    table = {
        '': {'': 0},
        '0': {'': 0},
        '1': {'': 1},
        '00': {'': 0},
        '01': {'': 1},
        '10': {'': 0},
        '11': {'': 1}
    }
    
    result = is_consistent(table, S, E, alphabet)
    expected = True
    
    if result == expected:
        print(f"  {GREEN}✓ PASS{RESET}: Table correctement identifiée comme consistante")
        return 1
    else:
        print(f"  {RED}✗ FAIL{RESET}: Attendu {expected}, obtenu {result}")
        return 0


def test_close_table_operation():
    """Test 4: Opération close_table"""
    print(f"\n{BOLD}Test 4: close_table - rendre une table close{RESET}")
    
    def mq(w):
        return w.endswith('1')
    
    S = {'', '0'}
    E = {''}
    alphabet = {'0', '1'}
    table = {
        '': {'': 0},
        '0': {'': 0},
        '00': {'': 0},
        '01': {'': 1}
    }
    
    close_table(table, S, E, alphabet, mq)
    
    if is_closed(table, S, E, alphabet):
        print(f"  {GREEN}✓ PASS{RESET}: Table rendue close avec succès")
        return 1
    else:
        print(f"  {RED}✗ FAIL{RESET}: Table toujours non-close après close_table")
        return 0


def test_construct_dfa_simple():
    """Test 5: Construction d'un DFA simple"""
    print(f"\n{BOLD}Test 5: construct_dfa - langage se terminant par '1'{RESET}")
    
    def mq(w):
        return w.endswith('1')
    
    S = {'', '0', '1'}
    E = {''}
    alphabet = {'0', '1'}
    table = {
        '': {'': 0},
        '0': {'': 0},
        '1': {'': 1},
        '00': {'': 0},
        '01': {'': 1},
        '10': {'': 0},
        '11': {'': 1}
    }
    
    states, initial, accept, trans = construct_dfa(table, S, E, alphabet)
    
    # Test sur quelques mots
    test_cases = [
        ('', False),
        ('1', True),
        ('0', False),
        ('01', True),
        ('10', False),
        ('101', True),
        ('1010', False)
    ]
    
    all_correct = True
    for word, expected in test_cases:
        result = simulate_dfa(word, states, initial, accept, trans, alphabet)
        if result != expected:
            print(f"  {RED}✗{RESET} Mot '{word}': attendu {expected}, obtenu {result}")
            all_correct = False
    
    if all_correct:
        print(f"  {GREEN}✓ PASS{RESET}: DFA construit correctement")
        return 1
    else:
        print(f"  {RED}✗ FAIL{RESET}: DFA incorrect")
        return 0


# ===== TESTS D'INTÉGRATION =====

def test_integration_ends_with_1():
    """Test 6: Intégration complète - mots se terminant par '1'"""
    print(f"\n{BOLD}Test 6: Intégration - langage se terminant par '1'{RESET}")
    
    def mq(w):
        return len(w) > 0 and w[-1] == '1'
    
    alphabet = {'0', '1'}
    
    try:
        states, initial, accept, trans, success = run_lstar_algorithm(mq, alphabet)
        
        if not success:
            print(f"  {RED}✗ FAIL{RESET}: L* n'a pas convergé")
            return 0
        
        # Tester le DFA appris
        test_cases = [
            ('', False), ('0', False), ('1', True),
            ('00', False), ('01', True), ('10', False), ('11', True),
            ('001', True), ('110', False), ('0101', True)
        ]
        
        errors = 0
        for word, expected in test_cases:
            result = simulate_dfa(word, states, initial, accept, trans, alphabet)
            if result != expected:
                errors += 1
        
        if errors == 0:
            print(f"  {GREEN}✓ PASS{RESET}: DFA appris correctement (0 erreurs)")
            return 2
        else:
            print(f"  {RED}✗ FAIL{RESET}: DFA avec {errors} erreurs")
            return 0
    except Exception as e:
        print(f"  {RED}✗ FAIL{RESET}: Exception - {str(e)}")
        return 0


def test_integration_contains_01():
    """Test 7: Intégration complète - mots contenant '01'"""
    print(f"\n{BOLD}Test 7: Intégration - langage contenant '01'{RESET}")
    
    def mq(w):
        return '01' in w
    
    alphabet = {'0', '1'}
    
    try:
        states, initial, accept, trans, success = run_lstar_algorithm(mq, alphabet)
        
        if not success:
            print(f"  {RED}✗ FAIL{RESET}: L* n'a pas convergé")
            return 0
        
        test_cases = [
            ('', False), ('0', False), ('1', False), ('01', True),
            ('10', False), ('001', True), ('010', True), ('101', True),
            ('00', False), ('11', False), ('0011', True)
        ]
        
        errors = 0
        for word, expected in test_cases:
            result = simulate_dfa(word, states, initial, accept, trans, alphabet)
            if result != expected:
                errors += 1
        
        if errors == 0:
            print(f"  {GREEN}✓ PASS{RESET}: DFA appris correctement (0 erreurs)")
            return 2
        else:
            print(f"  {RED}✗ FAIL{RESET}: DFA avec {errors} erreurs")
            return 0
    except Exception as e:
        print(f"  {RED}✗ FAIL{RESET}: Exception - {str(e)}")
        return 0


def test_integration_even_zeros():
    """Test 8: Intégration complète - nombre pair de 0"""
    print(f"\n{BOLD}Test 8: Intégration - nombre pair de '0'{RESET}")
    
    def mq(w):
        return w.count('0') % 2 == 0
    
    alphabet = {'0', '1'}
    
    try:
        states, initial, accept, trans, success = run_lstar_algorithm(mq, alphabet)
        
        if not success:
            print(f"  {RED}✗ FAIL{RESET}: L* n'a pas convergé")
            return 0
        
        test_cases = [
            ('', True), ('0', False), ('1', True), ('00', True),
            ('01', False), ('10', False), ('11', True), ('000', False),
            ('001', True), ('0011', True), ('101', False)
        ]
        
        errors = 0
        for word, expected in test_cases:
            result = simulate_dfa(word, states, initial, accept, trans, alphabet)
            if result != expected:
                errors += 1
        
        if errors == 0:
            print(f"  {GREEN}✓ PASS{RESET}: DFA appris correctement (0 erreurs)")
            return 2
        else:
            print(f"  {RED}✗ FAIL{RESET}: DFA avec {errors} erreurs")
            return 0
    except Exception as e:
        print(f"  {RED}✗ FAIL{RESET}: Exception - {str(e)}")
        return 0


def test_integration_empty_language():
    """Test 9: Intégration complète - langage vide"""
    print(f"\n{BOLD}Test 9: Intégration - langage vide{RESET}")
    
    def mq(w):
        return False
    
    alphabet = {'0', '1'}
    
    try:
        states, initial, accept, trans, success = run_lstar_algorithm(mq, alphabet)
        
        if not success:
            print(f"  {RED}✗ FAIL{RESET}: L* n'a pas convergé")
            return 0
        
        test_cases = [
            ('', False), ('0', False), ('1', False),
            ('00', False), ('01', False), ('10', False), ('11', False)
        ]
        
        errors = 0
        for word, expected in test_cases:
            result = simulate_dfa(word, states, initial, accept, trans, alphabet)
            if result != expected:
                errors += 1
        
        if errors == 0:
            print(f"  {GREEN}✓ PASS{RESET}: DFA appris correctement (0 erreurs)")
            return 2
        else:
            print(f"  {RED}✗ FAIL{RESET}: DFA avec {errors} erreurs")
            return 0
    except Exception as e:
        print(f"  {RED}✗ FAIL{RESET}: Exception - {str(e)}")
        return 0


def test_integration_all_strings():
    """Test 10: Intégration complète - tous les mots acceptés"""
    print(f"\n{BOLD}Test 10: Intégration - tous les mots acceptés{RESET}")
    
    def mq(w):
        return True
    
    alphabet = {'0', '1'}
    
    try:
        states, initial, accept, trans, success = run_lstar_algorithm(mq, alphabet)
        
        if not success:
            print(f"  {RED}✗ FAIL{RESET}: L* n'a pas convergé")
            return 0
        
        test_cases = [
            ('', True), ('0', True), ('1', True),
            ('00', True), ('01', True), ('10', True), ('11', True)
        ]
        
        errors = 0
        for word, expected in test_cases:
            result = simulate_dfa(word, states, initial, accept, trans, alphabet)
            if result != expected:
                errors += 1
        
        if errors == 0:
            print(f"  {GREEN}✓ PASS{RESET}: DFA appris correctement (0 erreurs)")
            return 2
        else:
            print(f"  {RED}✗ FAIL{RESET}: DFA avec {errors} erreurs")
            return 0
    except Exception as e:
        print(f"  {RED}✗ FAIL{RESET}: Exception - {str(e)}")
        return 0


def main():
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}{BOLD}   SUITE DE TESTS - ALGORITHME L*{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    tests = [
        ("Tests Unitaires", [
            test_is_closed_simple,
            test_is_closed_not_closed,
            test_is_consistent_simple,
            test_close_table_operation,
            test_construct_dfa_simple
        ]),
        ("Tests d'Intégration", [
            test_integration_ends_with_1,
            test_integration_contains_01,
            test_integration_even_zeros,
            test_integration_empty_language,
            test_integration_all_strings
        ])
    ]
    
    total_score = 0
    max_score = 0
    
    for category, test_list in tests:
        print(f"\n{BOLD}{BLUE}═══ {category} ═══{RESET}")
        for test_func in test_list:
            try:
                score = test_func()
                total_score += score
                max_score += (2 if 'integration' in test_func.__name__ else 1)
            except Exception as e:
                print(f"  {RED}✗ ERREUR{RESET}: {str(e)}")
                max_score += (2 if 'integration' in test_func.__name__ else 1)
    
    # Résumé final
    print(f"\n{BLUE}{'='*60}{RESET}")
    percentage = (total_score / max_score * 100) if max_score > 0 else 0
    print(f"{BOLD}RÉSULTAT FINAL: {total_score}/{max_score} points ({percentage:.1f}%){RESET}")
    
    if percentage >= 90:
        print(f"{GREEN}{BOLD}Excellent travail! 🎉{RESET}")
    elif percentage >= 70:
        print(f"{GREEN}Bon travail! Continuez comme ça! 👍{RESET}")
    elif percentage >= 50:
        print(f"{BLUE}Pas mal, mais il y a encore du travail! 💪{RESET}")
    else:
        print(f"{RED}Continuez à travailler, vous y arriverez! 📚{RESET}")
    
    print(f"{BLUE}{'='*60}{RESET}\n")
    
    return 0 if percentage >= 70 else 1


if __name__ == "__main__":
    sys.exit(main())
