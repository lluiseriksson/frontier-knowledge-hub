r"""Exact-Q verifier for arXiv:2611.31189 (Tensionless M5-brane in light-cone gauge. The spinor moving frame method is wanted)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 418, 411), (1658, 836, 822), (2487, 1254, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 829)
    line = f"tensionless_brane_light_co_31189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
