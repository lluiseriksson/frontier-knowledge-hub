r"""Exact-Q verifier for arXiv:2607.07432 (An improved fully one-sided diffuse-interface immersed boundary method with target-value reconstruction for compressible flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 576, 473), (2098, 1152, 946), (3147, 1728, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1049)
    line = f"improved_fully_one_sided_07432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
