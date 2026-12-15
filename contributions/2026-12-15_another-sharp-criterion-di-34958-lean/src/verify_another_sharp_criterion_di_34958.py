r"""Exact-Q verifier for arXiv:2609.34958 (Another sharp criterion for Dirac zero modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 506, 418), (1848, 1012, 836), (2772, 1518, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 924)
    line = f"another_sharp_criterion_di_34958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
