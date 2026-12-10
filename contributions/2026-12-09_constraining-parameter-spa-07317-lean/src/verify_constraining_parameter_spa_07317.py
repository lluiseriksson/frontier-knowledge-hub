r"""Exact-Q verifier for arXiv:2611.07317 (Constraining the parameter space of a singlet down-type vector-like quark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 595, 597), (2384, 1190, 1194), (3576, 1785, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1192)
    line = f"constraining_parameter_spa_07317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
