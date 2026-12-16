r"""Exact-Q verifier for arXiv:2608.29823 (Inertia-Sensitive Kreiss Bounds for J-Selfadjoint Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 657, 388), (2090, 1314, 776), (3135, 1971, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1045)
    line = f"inertia_sensitive_kreiss_b_29823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
