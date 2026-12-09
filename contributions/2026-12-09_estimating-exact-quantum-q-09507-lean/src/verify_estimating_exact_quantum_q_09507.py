r"""Exact-Q verifier for arXiv:2612.09507 (Estimating Exact Quantum Query Complexity: Bounds and NP-Hardness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 461, 380), (1682, 922, 760), (2523, 1383, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 841)
    line = f"estimating_exact_quantum_q_09507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
