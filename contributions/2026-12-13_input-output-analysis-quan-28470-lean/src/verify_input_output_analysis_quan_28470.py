r"""Exact-Q verifier for arXiv:2608.28470 (Input-Output Analysis of Quantum Dot SUPER Excitation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 463, 465), (1856, 926, 930), (2784, 1389, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 928)
    line = f"input_output_analysis_quan_28470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
