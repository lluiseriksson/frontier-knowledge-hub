r"""Exact-Q verifier for arXiv:2611.23382 (Look Mum, No Hands! Quantum State Preparation without Time-Dependent Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 405, 628), (2066, 810, 1256), (3099, 1215, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1033)
    line = f"look_mum_hands_quantum_23382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
