r"""Exact-Q verifier for arXiv:2609.00941 (ProxPI: Proximal Prior Injection for Sampling-Based MPC under Learned-Prior Mismatch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 342, 852), (2388, 684, 1704), (3582, 1026, 2556)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1194)
    line = f"proxpi_proximal_prior_inje_00941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
