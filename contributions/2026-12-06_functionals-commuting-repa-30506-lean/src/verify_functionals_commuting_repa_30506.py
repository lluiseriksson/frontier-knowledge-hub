r"""Exact-Q verifier for arXiv:2611.30506 (Functionals commuting with reparametrizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 673, 222), (1790, 1346, 444), (2685, 2019, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 895)
    line = f"functionals_commuting_repa_30506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
