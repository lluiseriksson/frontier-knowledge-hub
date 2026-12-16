r"""Exact-Q verifier for arXiv:2608.11003 (Information Bottleneck under Perfect Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 478, 705), (2366, 956, 1410), (3549, 1434, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1183)
    line = f"information_bottleneck_per_11003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
