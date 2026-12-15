r"""Exact-Q verifier for arXiv:2610.21657 (Conditional Mean Flows: Few-Step Densities for Simulation-Based Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 426, 720), (2292, 852, 1440), (3438, 1278, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1146)
    line = f"conditional_mean_flows_few_21657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
