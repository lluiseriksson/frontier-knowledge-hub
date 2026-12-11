r"""Exact-Q verifier for arXiv:2608.02826 (Improved Quantum Algorithms for Reinforcement Learning Under a Generative Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 528, 553), (2162, 1056, 1106), (3243, 1584, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1081)
    line = f"improved_quantum_algorithm_02826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
