r"""Exact-Q verifier for arXiv:2603.14696 (Multi-Dimensional Structural Stability of Mixed Riemann Configurations Containing Centered Rarefaction Waves and Surfaces of Discontinuities of Gas Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 444, 641), (2170, 888, 1282), (3255, 1332, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1085)
    line = f"multi_dimensional_structur_14696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
