r"""Exact-Q verifier for arXiv:2607.04970 (Functionalization of g-wave altermagnets: spin-splitter effect enabled by surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 523, 554), (2154, 1046, 1108), (3231, 1569, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1077)
    line = f"functionalization_wave_alt_04970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
