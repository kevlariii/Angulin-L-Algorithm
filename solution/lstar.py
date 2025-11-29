"""
Projet L* - Fichier Squelette
Complétez les 5 fonctions ci-dessous pour implémenter les composants de l'algorithme L*.
"""

def is_closed(table, S, E, alphabet):
    """
    Vérifie si la table d'observation est close.
    
    Une table est close si pour chaque mot s·a (où s ∈ S et a ∈ alphabet),
    il existe un mot t ∈ S tel que row(s·a) = row(t).
    
    Deux lignes sont égales si elles ont les mêmes valeurs pour tous les suffixes dans E.
    
    Args:
        table: dict - table[mot][suffixe] = 0 ou 1
        S: set - ensemble de mots préfixes
        E: set - ensemble de mots suffixes
        alphabet: set - ensemble de symboles
        
    Returns:
        bool - True si la table est close, False sinon
    """
    def get_row(word):
        """Get the row signature for a word as a tuple"""
        return tuple(table[word].get(e, 0) for e in sorted(E))
    
    # Get all rows in S
    s_rows = {get_row(s) for s in S}
    
    # Check each s·a
    for s in S:
        for a in alphabet:
            sa = s + a
            if sa in table:
                sa_row = get_row(sa)
                # Check if this row matches any row in S
                if sa_row not in s_rows:
                    return False
    
    return True


def is_consistent(table, S, E, alphabet):
    """
    Vérifie si la table d'observation est consistante.
    
    Une table est consistante si pour tous s1, s2 ∈ S tels que row(s1) = row(s2),
    on a row(s1·a) = row(s2·a) pour tout a ∈ alphabet.
    
    Args:
        table: dict - table[mot][suffixe] = 0 ou 1
        S: set - ensemble de mots préfixes
        E: set - ensemble de mots suffixes
        alphabet: set - ensemble de symboles
        
    Returns:
        bool - True si la table est consistante, False sinon
    """
    def get_row(word):
        """Get the row signature for a word as a tuple"""
        return tuple(table[word].get(e, 0) for e in sorted(E))
    
    # Check all pairs of strings in S
    s_list = list(S)
    for i in range(len(s_list)):
        for j in range(i + 1, len(s_list)):
            s1, s2 = s_list[i], s_list[j]
            
            # If row(s1) == row(s2)
            if get_row(s1) == get_row(s2):
                # Check if row(s1·a) == row(s2·a) for all a
                for a in alphabet:
                    s1a = s1 + a
                    s2a = s2 + a
                    if s1a in table and s2a in table:
                        if get_row(s1a) != get_row(s2a):
                            return False
    
    return True


def close_table(table, S, E, alphabet, membership_query):
    """
    Rend la table close en ajoutant des mots à S si nécessaire.
    
    Pour chaque s·a qui n'a pas de ligne équivalente dans S,
    ajouter s·a à S et remplir sa ligne dans la table.
    
    Args:
        table: dict - table d'observation (modifiée en place)
        S: set - ensemble de mots préfixes (modifié en place)
        E: set - ensemble de mots suffixes
        alphabet: set - ensemble de symboles
        membership_query: function - prend un mot, retourne True/False
        
    Returns:
        None - modifie table et S en place
    """
    def get_row(word):
        """Get the row signature for a word as a tuple"""
        return tuple(table[word].get(e, 0) for e in sorted(E))
    
    def fill_table_entry(word):
        """Fill table entries for a word"""
        if word not in table:
            table[word] = {}
        for e in E:
            table[word][e] = 1 if membership_query(word + e) else 0
    
    # Get all rows in S
    s_rows = {get_row(s) for s in S}
    
    # Find s·a that doesn't have equivalent row in S
    for s in list(S):  # Use list() to avoid modifying set during iteration
        for a in alphabet:
            sa = s + a
            if sa in table:
                sa_row = get_row(sa)
                if sa_row not in s_rows:
                    # Add s·a to S
                    S.add(sa)
                    s_rows.add(sa_row)
                    # Fill table for s·a and s·a·b for all b
                    fill_table_entry(sa)
                    for b in alphabet:
                        fill_table_entry(sa + b)
                    return  # Only add one at a time


def make_consistent(table, S, E, alphabet, membership_query):
    """
    Rend la table consistante en ajoutant des suffixes à E si nécessaire.
    
    Si deux mots s1, s2 ∈ S ont row(s1) = row(s2) mais row(s1·a) ≠ row(s2·a)
    pour un certain a ∈ alphabet, trouver un suffixe e ∈ E qui les distingue
    et ajouter a·e à E.
    
    Args:
        table: dict - table d'observation (modifiée en place)
        S: set - ensemble de mots préfixes
        E: set - ensemble de mots suffixes (modifié en place)
        alphabet: set - ensemble de symboles
        membership_query: function - prend un mot, retourne True/False
        
    Returns:
        None - modifie table et E en place
    """
    def get_row(word):
        """Get the row signature for a word as a tuple"""
        return tuple(table[word].get(e, 0) for e in sorted(E))
    
    def fill_column(suffix):
        """Fill a new column in the table for all rows"""
        for word in table:
            table[word][suffix] = 1 if membership_query(word + suffix) else 0
    
    # Check all pairs of strings in S
    s_list = list(S)
    for i in range(len(s_list)):
        for j in range(i + 1, len(s_list)):
            s1, s2 = s_list[i], s_list[j]
            
            # If row(s1) == row(s2)
            if get_row(s1) == get_row(s2):
                # Check if row(s1·a) != row(s2·a) for some a
                for a in alphabet:
                    s1a = s1 + a
                    s2a = s2 + a
                    if s1a in table and s2a in table:
                        # Find a suffix e in E that distinguishes s1·a and s2·a
                        for e in E:
                            if table[s1a].get(e, 0) != table[s2a].get(e, 0):
                                # Add a·e to E
                                new_suffix = a + e
                                if new_suffix not in E:
                                    E.add(new_suffix)
                                    fill_column(new_suffix)
                                    return  # Only add one at a time


def construct_dfa(table, S, E, alphabet):
    """
    Construit un AFD à partir d'une table close et consistante.
    
    Chaque ligne unique dans S représente un état.
    Les transitions sont définies par: δ(row(s), a) = row(s·a)
    L'état initial correspond à row(ε)
    Les états acceptants sont ceux où row(s)[ε] = 1
    
    Args:
        table: dict - table d'observation close et consistante
        S: set - ensemble de mots préfixes
        E: set - ensemble de mots suffixes
        alphabet: set - ensemble de symboles
        
    Returns:
        tuple: (states, initial_state, accept_states, transitions)
            - states: set d'identifiants d'états (utilisez des tuples de valeurs)
            - initial_state: identifiant de l'état initial
            - accept_states: set d'identifiants d'états acceptants
            - transitions: dict avec (état, symbole) -> état
    """
    def get_row(word):
        """Get the row signature for a word as a tuple"""
        return tuple(table[word].get(e, 0) for e in sorted(E))
    
    # Map each unique row to a representative string from S
    row_to_repr = {}
    for s in S:
        row = get_row(s)
        if row not in row_to_repr:
            row_to_repr[row] = s
    
    # States are the unique rows
    states = set(row_to_repr.keys())
    
    # Initial state is the row of empty string
    initial_state = get_row('')
    
    # Accept states are those where row[ε] = 1
    accept_states = set()
    for row in states:
        # Find a representative string for this row
        repr_str = row_to_repr[row]
        # Check if it's accepting (table[repr_str][''] == 1)
        if table[repr_str].get('', 0) == 1:
            accept_states.add(row)
    
    # Build transitions: δ(row(s), a) = row(s·a)
    transitions = {}
    for s in S:
        s_row = get_row(s)
        for a in alphabet:
            sa = s + a
            if sa in table:
                sa_row = get_row(sa)
                transitions[(s_row, a)] = sa_row
    
    return states, initial_state, accept_states, transitions
