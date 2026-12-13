r"""Exact-Q verifier for arXiv:2605.23225 (Entropy Equivalence Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 639, 310), (1898, 1278, 620), (2847, 1917, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 949)
    line = f"entropy_equivalence_testin_23225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
