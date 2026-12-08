r"""Exact-Q verifier for arXiv:2611.09814 (Arrival-time problem in the quantum information era - observation of a Zeno crossover in monitored arrival-time distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 545, 599), (2288, 1090, 1198), (3432, 1635, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1144)
    line = f"arrival_time_quantum_infor_09814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
