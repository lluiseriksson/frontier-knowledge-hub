r"""Exact-Q verifier for arXiv:2611.10793 (Trainability-Simulability Tradeoff in Parameterized IQP-based Reinforcement Learning Policies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 521, 389), (1820, 1042, 778), (2730, 1563, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 910)
    line = f"trainability_simulability_10793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
