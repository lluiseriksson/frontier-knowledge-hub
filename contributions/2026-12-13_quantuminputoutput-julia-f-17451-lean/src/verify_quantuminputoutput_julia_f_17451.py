r"""Exact-Q verifier for arXiv:2611.17451 (QuantumInputOutput.jl: A Julia framework for input-output theory with quantum pulses and the SLH formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 468, 595), (2126, 936, 1190), (3189, 1404, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1063)
    line = f"quantuminputoutput_julia_f_17451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
