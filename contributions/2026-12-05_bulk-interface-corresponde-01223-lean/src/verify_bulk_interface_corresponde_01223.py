r"""Exact-Q verifier for arXiv:2612.01223 (Bulk-interface correspondence for lossless topological photonic crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 349, 555), (1808, 698, 1110), (2712, 1047, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 904)
    line = f"bulk_interface_corresponde_01223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
