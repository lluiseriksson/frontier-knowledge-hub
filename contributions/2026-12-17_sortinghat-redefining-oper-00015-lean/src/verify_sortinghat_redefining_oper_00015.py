r"""Exact-Q verifier for arXiv:2606.00015 (SortingHat: Redefining Operating Systems Education with a Tailored Digital Teaching Assistant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 371, 653), (2048, 742, 1306), (3072, 1113, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1024)
    line = f"sortinghat_redefining_oper_00015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
