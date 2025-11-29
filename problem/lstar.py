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
    # TODO: Implémenter cette fonction
    pass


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
    # TODO: Implémenter cette fonction
    pass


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
    # TODO: Implémenter cette fonction
    pass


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
    # TODO: Implémenter cette fonction
    pass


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
    # TODO: Implémenter cette fonction
    pass
