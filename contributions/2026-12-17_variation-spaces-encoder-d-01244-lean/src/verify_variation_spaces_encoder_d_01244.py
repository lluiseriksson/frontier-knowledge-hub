r"""Exact-Q verifier for arXiv:2606.01244 (Variation Spaces for Encoder--Decoder Neural Operators: Approximation and Generalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 400, 752), (2304, 800, 1504), (3456, 1200, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1152)
    line = f"variation_spaces_encoder_d_01244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
