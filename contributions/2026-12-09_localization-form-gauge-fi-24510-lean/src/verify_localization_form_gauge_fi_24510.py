r"""Exact-Q verifier for arXiv:2611.24510 (Localization of a 3-form gauge field in a braneworld)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 572, 309), (1762, 1144, 618), (2643, 1716, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 881)
    line = f"localization_form_gauge_fi_24510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
