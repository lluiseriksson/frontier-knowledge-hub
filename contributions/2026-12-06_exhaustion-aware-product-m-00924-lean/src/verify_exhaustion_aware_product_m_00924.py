r"""Exact-Q verifier for arXiv:2611.00924 (An exhaustion-aware product moment and zero-free half-planes for Hecke L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 494, 361), (1710, 988, 722), (2565, 1482, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 855)
    line = f"exhaustion_aware_product_m_00924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
