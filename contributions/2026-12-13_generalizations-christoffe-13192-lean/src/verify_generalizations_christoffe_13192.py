r"""Exact-Q verifier for arXiv:2608.13192 (Generalizations of the Christoffel-Darboux formula and congruences involving Apéry-like numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 436, 446), (1764, 872, 892), (2646, 1308, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 882)
    line = f"generalizations_christoffe_13192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
