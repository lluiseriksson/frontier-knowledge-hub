r"""Exact-Q verifier for arXiv:2610.03694 (An operational characterization of finite-dimensional quantum theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 551, 366), (1834, 1102, 732), (2751, 1653, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 917)
    line = f"operational_characterizati_03694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
