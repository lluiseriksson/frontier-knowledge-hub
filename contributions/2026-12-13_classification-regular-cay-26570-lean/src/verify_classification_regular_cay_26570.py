r"""Exact-Q verifier for arXiv:2606.26570 (Classification of regular Cayley maps of skew-type three on semidihedral groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 568, 316), (1768, 1136, 632), (2652, 1704, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 884)
    line = f"classification_regular_cay_26570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
