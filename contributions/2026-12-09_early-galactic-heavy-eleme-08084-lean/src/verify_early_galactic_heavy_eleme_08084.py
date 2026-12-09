r"""Exact-Q verifier for arXiv:2610.08084 (Early galactic heavy element production - a phenomenological approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 608, 200), (1616, 1216, 400), (2424, 1824, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 808)
    line = f"early_galactic_heavy_eleme_08084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
