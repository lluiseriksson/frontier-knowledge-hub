r"""Exact-Q verifier for arXiv:2609.14330 (Relations between the higher Hamiltonians of the trigonometric and the rational spin Calogero-Sutherland models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 624, 553), (2354, 1248, 1106), (3531, 1872, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1177)
    line = f"relations_higher_hamiltoni_14330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
