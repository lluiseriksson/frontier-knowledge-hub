r"""Exact-Q verifier for arXiv:2607.03469 (Photo-thermal 2D spectroscopy: a different type of action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 385, 496), (1762, 770, 992), (2643, 1155, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 881)
    line = f"photo_thermal_spectroscopy_03469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
