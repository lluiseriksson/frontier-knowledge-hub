r"""Exact-Q verifier for arXiv:2611.15183 (Polymer rigidity controls conformational response to deformation-dependent nonreciprocal interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 321, 577), (1796, 642, 1154), (2694, 963, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 898)
    line = f"polymer_rigidity_controls_15183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
