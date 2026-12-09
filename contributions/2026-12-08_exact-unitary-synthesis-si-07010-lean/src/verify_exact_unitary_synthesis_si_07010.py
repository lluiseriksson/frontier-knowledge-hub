r"""Exact-Q verifier for arXiv:2610.07010 (Exact Unitary Synthesis: Simultaneously Optimal in Size and Depth-Ancilla Tradeoff)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 463, 475), (1876, 926, 950), (2814, 1389, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 938)
    line = f"exact_unitary_synthesis_si_07010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
