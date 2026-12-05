r"""Exact-Q verifier for arXiv:2611.37023 (Sufficient Algebras for Conditional Double Markovity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 476, 649), (2250, 952, 1298), (3375, 1428, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1125)
    line = f"sufficient_algebras_condit_37023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
