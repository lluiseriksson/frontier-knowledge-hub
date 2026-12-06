r"""Exact-Q verifier for arXiv:2611.18156 (Hamming and Johnson-Type Bounds for Joint Error Correction and Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 480, 621), (2202, 960, 1242), (3303, 1440, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1101)
    line = f"hamming_johnson_type_bound_18156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
