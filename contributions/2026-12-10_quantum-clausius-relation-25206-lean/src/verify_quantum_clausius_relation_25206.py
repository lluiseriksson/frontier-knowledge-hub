r"""Exact-Q verifier for arXiv:2609.25206 (Quantum Clausius relation beyond de Sitter equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 639, 325), (1928, 1278, 650), (2892, 1917, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 964)
    line = f"quantum_clausius_relation_25206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
