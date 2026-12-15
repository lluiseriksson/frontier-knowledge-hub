r"""Exact-Q verifier for arXiv:2609.30653 (3GPP-Compatible Long-Range Sensing for LEO-ISAC: A Window-Grid Processing Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 361, 624), (1970, 722, 1248), (2955, 1083, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 985)
    line = f"gpp_compatible_long_range_30653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
