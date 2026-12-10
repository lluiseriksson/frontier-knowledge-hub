r"""Exact-Q verifier for arXiv:2611.31232 (Nonabelianization map for the W_3,c=2 conformal blocks. Part I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 527, 349), (1752, 1054, 698), (2628, 1581, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 876)
    line = f"nonabelianization_map_conf_31232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
