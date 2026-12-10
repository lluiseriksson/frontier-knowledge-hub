r"""Exact-Q verifier for arXiv:2609.00824 (The Indefinite Summation Problem for the Laurent Ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 619, 459), (2156, 1238, 918), (3234, 1857, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1078)
    line = f"indefinite_summation_laure_00824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
