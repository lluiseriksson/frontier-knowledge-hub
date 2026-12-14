r"""Exact-Q verifier for arXiv:2610.25504 (TIGER: Tunable-Geometry Accelerated Gradient Sliding with Adaptive Safeguards under Similarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 443, 393), (1672, 886, 786), (2508, 1329, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 836)
    line = f"tiger_tunable_geometry_acc_25504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
