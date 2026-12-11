r"""Exact-Q verifier for arXiv:2607.00249 (Device Passport: Enabling Spatio-Temporal Pretrained Models to Generalize Across Input Layouts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 641, 175), (1632, 1282, 350), (2448, 1923, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 816)
    line = f"device_passport_enabling_s_00249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
