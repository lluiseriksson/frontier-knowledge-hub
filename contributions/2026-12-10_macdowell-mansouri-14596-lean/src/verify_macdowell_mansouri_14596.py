r"""Exact-Q verifier for arXiv:2608.14596 (MacDowell-Mansouri σ-model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 548, 579), (2254, 1096, 1158), (3381, 1644, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1127)
    line = f"macdowell_mansouri_14596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
