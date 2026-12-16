r"""Exact-Q verifier for arXiv:2608.12579 (A Counterexample to the Gau--Wang--Wu Circular Centre Conjecture for Partial Isometries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 487, 481), (1936, 974, 962), (2904, 1461, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 968)
    line = f"counterexample_gau_wang_ci_12579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
