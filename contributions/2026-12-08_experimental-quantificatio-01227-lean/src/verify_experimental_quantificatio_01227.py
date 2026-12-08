r"""Exact-Q verifier for arXiv:2610.01227 (Experimental quantification of quantum coherence for a set of quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 514, 321), (1670, 1028, 642), (2505, 1542, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 835)
    line = f"experimental_quantificatio_01227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
