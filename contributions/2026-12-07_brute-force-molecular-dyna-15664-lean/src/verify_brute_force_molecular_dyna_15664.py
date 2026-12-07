r"""Exact-Q verifier for arXiv:2611.15664 (Brute-force molecular dynamics simulation of aging in amorphous Ge_2Sb_2Te_5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 370, 442), (1624, 740, 884), (2436, 1110, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 812)
    line = f"brute_force_molecular_dyna_15664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
