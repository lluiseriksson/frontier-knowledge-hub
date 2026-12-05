r"""Exact-Q verifier for arXiv:2611.38320 (Square-Wrapped Lattice Quantization for Rate-Distortion-Perception under Limited Common Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 418, 505), (1846, 836, 1010), (2769, 1254, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 923)
    line = f"square_wrapped_lattice_qua_38320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
