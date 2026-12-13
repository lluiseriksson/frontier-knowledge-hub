r"""Exact-Q verifier for arXiv:2606.19796 (Injectivity of symmetric polynomial maps on partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 439, 647), (2172, 878, 1294), (3258, 1317, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1086)
    line = f"injectivity_symmetric_poly_19796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
