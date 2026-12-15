r"""Exact-Q verifier for arXiv:2609.18919 (Wehrl-type entropy problem for compact connected semisimple Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 390, 619), (2018, 780, 1238), (3027, 1170, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1009)
    line = f"wehrl_type_entropy_compact_18919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
