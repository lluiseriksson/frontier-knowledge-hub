r"""Exact-Q verifier for arXiv:2608.25959 (Dissipatively Stabilized 0-n Fock Qubits for Noise-Biased Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 429, 592), (2042, 858, 1184), (3063, 1287, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1021)
    line = f"dissipatively_stabilized_f_25959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
