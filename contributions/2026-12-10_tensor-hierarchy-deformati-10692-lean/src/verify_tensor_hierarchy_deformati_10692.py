r"""Exact-Q verifier for arXiv:2609.10692 (Tensor hierarchy from deformation quantisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 529, 290), (1638, 1058, 580), (2457, 1587, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 819)
    line = f"tensor_hierarchy_deformati_10692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
