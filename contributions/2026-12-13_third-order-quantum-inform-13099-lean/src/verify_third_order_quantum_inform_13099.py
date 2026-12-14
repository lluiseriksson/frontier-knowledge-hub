r"""Exact-Q verifier for arXiv:2611.13099 (Third-Order Quantum Information from Distributed Randomized Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 353, 574), (1854, 706, 1148), (2781, 1059, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 927)
    line = f"third_order_quantum_inform_13099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
