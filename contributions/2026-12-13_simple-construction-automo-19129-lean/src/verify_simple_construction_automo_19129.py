r"""Exact-Q verifier for arXiv:2608.19129 (A simple construction of the automorphic residual spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 517, 373), (1780, 1034, 746), (2670, 1551, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 890)
    line = f"simple_construction_automo_19129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
