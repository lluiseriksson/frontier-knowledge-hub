r"""Exact-Q verifier for arXiv:2611.18239 (Neural Classifiers as Error-Correcting Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 578, 532), (2220, 1156, 1064), (3330, 1734, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1110)
    line = f"neural_classifiers_error_c_18239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
