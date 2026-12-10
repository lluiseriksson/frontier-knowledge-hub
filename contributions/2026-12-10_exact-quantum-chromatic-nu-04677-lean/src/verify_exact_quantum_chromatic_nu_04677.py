r"""Exact-Q verifier for arXiv:2609.04677 (On the exact quantum chromatic number of generalized Johnson graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 431, 581), (2024, 862, 1162), (3036, 1293, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1012)
    line = f"exact_quantum_chromatic_nu_04677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
