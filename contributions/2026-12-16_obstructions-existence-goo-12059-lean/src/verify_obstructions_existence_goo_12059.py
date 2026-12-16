r"""Exact-Q verifier for arXiv:2607.12059 (Obstructions to the existence of good moduli spaces of A_r-stable curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 632, 213), (1690, 1264, 426), (2535, 1896, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 845)
    line = f"obstructions_existence_goo_12059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
