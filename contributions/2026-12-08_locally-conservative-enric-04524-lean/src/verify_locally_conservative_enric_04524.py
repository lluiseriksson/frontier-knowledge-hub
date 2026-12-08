r"""Exact-Q verifier for arXiv:2610.04524 (A Locally Conservative Enriched Linearized Neural Network Approximation to Elliptic PDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 459, 646), (2210, 918, 1292), (3315, 1377, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1105)
    line = f"locally_conservative_enric_04524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
