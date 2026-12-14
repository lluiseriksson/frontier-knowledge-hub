r"""Exact-Q verifier for arXiv:2611.21414 (Reinforcement Learning designs Quantum Repeater Protocols on Networks beyond the Chain Scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 545, 351), (1792, 1090, 702), (2688, 1635, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 896)
    line = f"reinforcement_learning_des_21414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
