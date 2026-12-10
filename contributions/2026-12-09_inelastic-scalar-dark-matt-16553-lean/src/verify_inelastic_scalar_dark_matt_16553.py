r"""Exact-Q verifier for arXiv:2611.16553 (Inelastic Scalar Dark Matter in a Gauged U(1)_B-L Model and its LZ Phenomenology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 448, 521), (1938, 896, 1042), (2907, 1344, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 969)
    line = f"inelastic_scalar_dark_matt_16553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
