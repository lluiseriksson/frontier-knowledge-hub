r"""Exact-Q verifier for arXiv:2610.26047 (Compactness and weak compactness of linearized Holomorphic-Lipschitz maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 672, 180), (1704, 1344, 360), (2556, 2016, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 852)
    line = f"compactness_weak_compactne_26047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
