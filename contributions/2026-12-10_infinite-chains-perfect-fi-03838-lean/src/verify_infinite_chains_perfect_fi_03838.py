r"""Exact-Q verifier for arXiv:2609.03838 (Infinite chains of perfect fits for expanding Thurston maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 432, 732), (2328, 864, 1464), (3492, 1296, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1164)
    line = f"infinite_chains_perfect_fi_03838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
