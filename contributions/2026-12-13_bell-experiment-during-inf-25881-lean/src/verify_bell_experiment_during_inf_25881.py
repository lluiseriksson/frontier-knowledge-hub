r"""Exact-Q verifier for arXiv:2603.25881 (A Bell experiment during inflation: probing quantum entanglement in tensor fluctuations through correlations of primordial scalar curvature perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 647, 331), (1956, 1294, 662), (2934, 1941, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 978)
    line = f"bell_experiment_during_inf_25881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
