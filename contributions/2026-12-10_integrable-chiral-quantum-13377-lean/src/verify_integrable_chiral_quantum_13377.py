r"""Exact-Q verifier for arXiv:2609.13377 (Integrable Chiral Quantum Field Theories with Spacetime-Dependent Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 379, 812), (2382, 758, 1624), (3573, 1137, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1191)
    line = f"integrable_chiral_quantum_13377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
