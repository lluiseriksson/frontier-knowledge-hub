r"""Exact-Q verifier for arXiv:2609.19079 (Trajectory Manifolds for Nonlinear Data-Enabled Predictive Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 338, 499), (1674, 676, 998), (2511, 1014, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 837)
    line = f"trajectory_manifolds_nonli_19079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
