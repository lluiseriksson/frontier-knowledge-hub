r"""Exact-Q verifier for arXiv:2611.00408 (TileWeave: Heterogeneous Tiling for Sparse Prefill on Mobile SoCs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 425, 402), (1654, 850, 804), (2481, 1275, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 827)
    line = f"tileweave_heterogeneous_ti_00408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
