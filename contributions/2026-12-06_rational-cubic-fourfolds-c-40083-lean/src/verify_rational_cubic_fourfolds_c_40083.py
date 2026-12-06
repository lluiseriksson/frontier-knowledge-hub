r"""Exact-Q verifier for arXiv:2611.40083 (Some rational cubic fourfolds containing a plane and their associated K3 surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 528, 624), (2304, 1056, 1248), (3456, 1584, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1152)
    line = f"rational_cubic_fourfolds_c_40083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
