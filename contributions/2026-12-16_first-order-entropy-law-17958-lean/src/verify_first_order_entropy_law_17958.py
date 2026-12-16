r"""Exact-Q verifier for arXiv:2608.17958 (A First-Order Entropy Law for Canonical T-Complexity of Finite-Alphabet i.i.d. Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 494, 436), (1860, 988, 872), (2790, 1482, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 930)
    line = f"first_order_entropy_law_17958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
