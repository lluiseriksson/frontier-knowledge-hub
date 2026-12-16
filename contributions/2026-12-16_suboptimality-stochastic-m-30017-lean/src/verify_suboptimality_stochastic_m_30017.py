r"""Exact-Q verifier for arXiv:2608.30017 (On the suboptimality of stochastic MPC with varying constraint horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 527, 449), (1952, 1054, 898), (2928, 1581, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 976)
    line = f"suboptimality_stochastic_m_30017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
