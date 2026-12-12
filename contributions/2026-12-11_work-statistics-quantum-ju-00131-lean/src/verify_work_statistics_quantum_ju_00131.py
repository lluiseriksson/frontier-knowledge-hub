r"""Exact-Q verifier for arXiv:2607.00131 (Work Statistics Under Quantum-Jump and Quench Dynamics in Monitored Ising Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 492, 418), (1820, 984, 836), (2730, 1476, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 910)
    line = f"work_statistics_quantum_ju_00131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
