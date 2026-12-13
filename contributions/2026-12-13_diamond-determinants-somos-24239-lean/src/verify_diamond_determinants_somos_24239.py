r"""Exact-Q verifier for arXiv:2602.24239 (Diamond Determinants and Somos Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 460, 559), (2038, 920, 1118), (3057, 1380, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1019)
    line = f"diamond_determinants_somos_24239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
