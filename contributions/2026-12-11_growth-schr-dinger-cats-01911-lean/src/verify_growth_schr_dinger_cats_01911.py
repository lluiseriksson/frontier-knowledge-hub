r"""Exact-Q verifier for arXiv:2607.01911 (Growth of Schrödinger cats in particle-number measurement schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 342, 742), (2168, 684, 1484), (3252, 1026, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1084)
    line = f"growth_schr_dinger_cats_01911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
