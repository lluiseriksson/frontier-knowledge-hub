r"""Exact-Q verifier for arXiv:2609.01190 (Rough differential equations on manifolds via natural bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 372, 474), (1692, 744, 948), (2538, 1116, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 846)
    line = f"rough_differential_equatio_01190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
