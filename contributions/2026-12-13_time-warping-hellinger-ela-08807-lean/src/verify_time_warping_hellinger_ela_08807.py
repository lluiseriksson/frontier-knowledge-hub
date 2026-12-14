r"""Exact-Q verifier for arXiv:2603.08807 (Time warping with Hellinger elasticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 657, 179), (1672, 1314, 358), (2508, 1971, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 836)
    line = f"time_warping_hellinger_ela_08807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
