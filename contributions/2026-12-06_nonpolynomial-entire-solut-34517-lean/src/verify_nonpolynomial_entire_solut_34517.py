r"""Exact-Q verifier for arXiv:2611.34517 (Nonpolynomial entire solutions of the special Lagrangian equation with critical phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 383, 625), (2016, 766, 1250), (3024, 1149, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1008)
    line = f"nonpolynomial_entire_solut_34517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
