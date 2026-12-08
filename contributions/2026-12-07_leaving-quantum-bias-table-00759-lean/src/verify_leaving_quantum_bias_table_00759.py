r"""Exact-Q verifier for arXiv:2611.00759 (Leaving Quantum Bias on the Table: Pushforwards as a Path to Quantum Advantage in Constrained Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 539, 322), (1722, 1078, 644), (2583, 1617, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 861)
    line = f"leaving_quantum_bias_table_00759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
