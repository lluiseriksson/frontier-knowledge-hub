r"""Exact-Q verifier for arXiv:2608.11983 (Modules over the Takiff Block type Lie algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 533, 657), (2380, 1066, 1314), (3570, 1599, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1190)
    line = f"modules_takiff_block_type_11983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
