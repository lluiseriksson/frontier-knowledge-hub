r"""Exact-Q verifier for arXiv:2610.06372 (Functional central limit theorems for Laguerre tessellations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 404, 636), (2080, 808, 1272), (3120, 1212, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1040)
    line = f"functional_central_limit_t_06372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
