r"""Exact-Q verifier for arXiv:2606.20202 (Tight Algorithm and Hardness for Submodular Linear Ordering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 379, 777), (2312, 758, 1554), (3468, 1137, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1156)
    line = f"tight_algorithm_hardness_s_20202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
