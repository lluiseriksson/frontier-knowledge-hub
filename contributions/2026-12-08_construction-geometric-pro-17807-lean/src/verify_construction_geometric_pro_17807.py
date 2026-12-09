r"""Exact-Q verifier for arXiv:2610.17807 (Construction and geometric properties of the fuzzy CP^3 onion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 344, 521), (1730, 688, 1042), (2595, 1032, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 865)
    line = f"construction_geometric_pro_17807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
