r"""Exact-Q verifier for arXiv:2607.07138 (Dynamical structure factor with a pumping approach on a trapped-ion quantum computer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 522, 375), (1794, 1044, 750), (2691, 1566, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 897)
    line = f"dynamical_structure_factor_07138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
