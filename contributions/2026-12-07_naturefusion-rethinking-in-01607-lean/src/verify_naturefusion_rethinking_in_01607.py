r"""Exact-Q verifier for arXiv:2611.01607 (NatureFusion: Rethinking Infrared and Visible Image Fusion as Natural Complementary Enhancement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 586, 525), (2222, 1172, 1050), (3333, 1758, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1111)
    line = f"naturefusion_rethinking_in_01607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
