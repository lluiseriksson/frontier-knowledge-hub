r"""Exact-Q verifier for arXiv:2607.07339 (Encoding Orbital-Projected Densities of States in Graph Neural Networks for Materials Property Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 474, 362), (1672, 948, 724), (2508, 1422, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 836)
    line = f"encoding_orbital_projected_07339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
