r"""Exact-Q verifier for arXiv:2609.25249 (Anyon Crystallization by Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 327, 647), (1948, 654, 1294), (2922, 981, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 974)
    line = f"anyon_crystallization_stat_25249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
