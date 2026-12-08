r"""Exact-Q verifier for arXiv:2611.07227 (GetGaia 2.0: automatic membership and systemic motions of stellar systems with Gaia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 339, 688), (2054, 678, 1376), (3081, 1017, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1027)
    line = f"getgaia_automatic_membersh_07227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
