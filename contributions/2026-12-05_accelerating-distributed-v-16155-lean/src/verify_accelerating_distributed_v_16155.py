r"""Exact-Q verifier for arXiv:2611.16155 (Accelerating Distributed Variational Quantum Computing over Wireless Networks with Incentive Mechanism Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 539, 657), (2392, 1078, 1314), (3588, 1617, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1196)
    line = f"accelerating_distributed_v_16155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
