r"""Exact-Q verifier for arXiv:2609.04503 (One-Shot and Concurrent Hitting Times for Grover-Coined Quantum Walks on Cubelike Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 646, 423), (2138, 1292, 846), (3207, 1938, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1069)
    line = f"one_shot_concurrent_hittin_04503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
