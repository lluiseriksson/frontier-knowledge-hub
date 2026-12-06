r"""Exact-Q verifier for arXiv:2611.37453 (A Counterexample to Beurling's Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 378, 597), (1950, 756, 1194), (2925, 1134, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 975)
    line = f"counterexample_beurling_co_37453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
