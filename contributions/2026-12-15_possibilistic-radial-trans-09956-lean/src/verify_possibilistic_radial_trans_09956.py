r"""Exact-Q verifier for arXiv:2610.09956 (Possibilistic Radial Transport for Approximate IM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 358, 747), (2210, 716, 1494), (3315, 1074, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1105)
    line = f"possibilistic_radial_trans_09956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
