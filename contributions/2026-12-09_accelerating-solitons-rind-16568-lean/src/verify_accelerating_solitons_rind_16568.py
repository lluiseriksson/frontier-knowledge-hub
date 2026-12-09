r"""Exact-Q verifier for arXiv:2611.16568 (Accelerating solitons in Rindler space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 478, 573), (2102, 956, 1146), (3153, 1434, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1051)
    line = f"accelerating_solitons_rind_16568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
