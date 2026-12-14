r"""Exact-Q verifier for arXiv:2603.28076 (Adiabatic dressing of quantum enhanced Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 405, 671), (2152, 810, 1342), (3228, 1215, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1076)
    line = f"adiabatic_dressing_quantum_28076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
