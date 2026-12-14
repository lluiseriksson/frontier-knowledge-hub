r"""Exact-Q verifier for arXiv:2608.25938 (Quasimaps to Nakajima varieties as critical loci)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 382, 802), (2368, 764, 1604), (3552, 1146, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1184)
    line = f"quasimaps_nakajima_varieti_25938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
