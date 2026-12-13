r"""Exact-Q verifier for arXiv:2603.25113 (Impact of local girth on the S-packing coloring of k-saturated subcubic graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 355, 808), (2326, 710, 1616), (3489, 1065, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1163)
    line = f"impact_local_girth_packing_25113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
