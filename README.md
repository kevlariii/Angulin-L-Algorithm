# Angulin-L-Algorithm
Projet expérimental autour de l’implémentation de l’algorithme L* d’Angluin. <br>
Le problème (`problem.md`), le code de départ (`problem/lstar.py` et `problem/test_lstar.py`) ainsi que la solution (dossier `solution/`) ont tous été générés avec Claude Sonnet 4.5. <br>
Ce dépôt fait partie d’une expérimentation visant à évaluer la capacité des assistants IA à formuler et résoudre des projets numériques de niveau universitaire. <br>

### Exécution des tests
Clonez le dépôt puis lancez simplement :

```bash
python solution/test_lstar.py
```

### Résultats 

```bash
============================================================
   SUITE DE TESTS - ALGORITHME L*
============================================================

═══ Tests Unitaires ═══

Test 1: is_closed - table close
  ✓ PASS: Table correctement identifiée comme close

Test 2: is_closed - table non-close
  ✗ FAIL: Attendu False, obtenu True

Test 3: is_consistent - table consistante
  ✓ PASS: Table correctement identifiée comme consistante

Test 4: close_table - rendre une table close
  ✓ PASS: Table rendue close avec succès

Test 5: construct_dfa - langage se terminant par '1'
  ✓ PASS: DFA construit correctement

═══ Tests d'Intégration ═══

Test 6: Intégration - langage se terminant par '1'
  ✓ PASS: DFA appris correctement (0 erreurs)

Test 7: Intégration - langage contenant '01'
  ✓ PASS: DFA appris correctement (0 erreurs)

Test 8: Intégration - nombre pair de '0'
  ✓ PASS: DFA appris correctement (0 erreurs)

Test 9: Intégration - langage vide
  ✓ PASS: DFA appris correctement (0 erreurs)

Test 10: Intégration - tous les mots acceptés
  ✓ PASS: DFA appris correctement (0 erreurs)

============================================================
RÉSULTAT FINAL: 14/15 points (93.3%)
Excellent travail! 🎉
============================================================
```
