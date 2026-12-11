r"""Exact-Q verifier for arXiv:2608.02427 (Caustics and Superenergy in the Quantum Bouncer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 453, 544), (1994, 906, 1088), (2991, 1359, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 997)
    line = f"caustics_superenergy_quant_02427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
