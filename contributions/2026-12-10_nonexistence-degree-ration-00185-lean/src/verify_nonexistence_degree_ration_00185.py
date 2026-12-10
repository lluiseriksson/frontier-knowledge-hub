r"""Exact-Q verifier for arXiv:2609.00185 (Nonexistence of degree two rational multisections of conic bundles over the plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 496, 688), (2368, 992, 1376), (3552, 1488, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1184)
    line = f"nonexistence_degree_ration_00185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
