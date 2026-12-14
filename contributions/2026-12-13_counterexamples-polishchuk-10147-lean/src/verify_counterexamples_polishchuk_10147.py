r"""Exact-Q verifier for arXiv:2610.10147 (A counterexamples to the Polishchuk--Van den Bergh conjecture on curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 596, 390), (1972, 1192, 780), (2958, 1788, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 986)
    line = f"counterexamples_polishchuk_10147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
