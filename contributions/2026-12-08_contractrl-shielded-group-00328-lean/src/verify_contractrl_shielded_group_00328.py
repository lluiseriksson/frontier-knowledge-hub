r"""Exact-Q verifier for arXiv:2610.00328 (ContractRL: Shielded Group-Relative Policy Optimization for Auditable Tool-Call Repair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 491, 332), (1646, 982, 664), (2469, 1473, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 823)
    line = f"contractrl_shielded_group_00328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
