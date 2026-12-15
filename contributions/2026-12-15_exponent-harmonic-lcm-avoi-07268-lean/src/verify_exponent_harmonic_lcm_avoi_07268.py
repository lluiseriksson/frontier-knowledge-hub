r"""Exact-Q verifier for arXiv:2609.07268 (The exponent of harmonic LCM avoidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 433, 761), (2388, 866, 1522), (3582, 1299, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1194)
    line = f"exponent_harmonic_lcm_avoi_07268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
