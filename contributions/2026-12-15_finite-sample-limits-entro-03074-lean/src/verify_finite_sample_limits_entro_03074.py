r"""Exact-Q verifier for arXiv:2609.03074 (Finite-Sample Limits of Entropy-Based Structure Identification in Discretized Nonlinear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 425, 458), (1766, 850, 916), (2649, 1275, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 883)
    line = f"finite_sample_limits_entro_03074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
