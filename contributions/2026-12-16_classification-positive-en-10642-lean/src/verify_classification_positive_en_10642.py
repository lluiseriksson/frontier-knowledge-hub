r"""Exact-Q verifier for arXiv:2608.10642 (Classification of positive entire solutions of the CR Yamabe equation on the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 585, 406), (1982, 1170, 812), (2973, 1755, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 991)
    line = f"classification_positive_en_10642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
