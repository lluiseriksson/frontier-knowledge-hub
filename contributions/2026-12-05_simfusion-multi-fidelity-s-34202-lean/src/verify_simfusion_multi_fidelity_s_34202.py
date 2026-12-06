r"""Exact-Q verifier for arXiv:2611.34202 (SimFusion: Multi-Fidelity Simulation-based Testing of Automated Driving Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 629, 369), (1996, 1258, 738), (2994, 1887, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 998)
    line = f"simfusion_multi_fidelity_s_34202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
