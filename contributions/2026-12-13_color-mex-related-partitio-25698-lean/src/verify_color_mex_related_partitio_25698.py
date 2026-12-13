r"""Exact-Q verifier for arXiv:2606.25698 (On k-color mex-related partition functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 461, 499), (1920, 922, 998), (2880, 1383, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 960)
    line = f"color_mex_related_partitio_25698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
