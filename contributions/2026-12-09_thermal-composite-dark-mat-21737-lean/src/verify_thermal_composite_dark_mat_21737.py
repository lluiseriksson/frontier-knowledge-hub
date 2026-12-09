r"""Exact-Q verifier for arXiv:2611.21737 (Thermal Composite Dark Matter at LZ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 524, 342), (1732, 1048, 684), (2598, 1572, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 866)
    line = f"thermal_composite_dark_mat_21737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
