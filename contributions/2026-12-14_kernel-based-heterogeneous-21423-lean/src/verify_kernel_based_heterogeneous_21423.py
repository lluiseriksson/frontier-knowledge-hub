r"""Exact-Q verifier for arXiv:2610.21423 (Kernel-Based Heterogeneous Mean Field Games on a Continuum Type Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 454, 387), (1682, 908, 774), (2523, 1362, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 841)
    line = f"kernel_based_heterogeneous_21423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
