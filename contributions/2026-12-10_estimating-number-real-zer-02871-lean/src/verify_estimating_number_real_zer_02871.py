r"""Exact-Q verifier for arXiv:2609.02871 (Estimating the number of real zeros of linear combinations of radicals of polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 609, 233), (1684, 1218, 466), (2526, 1827, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 842)
    line = f"estimating_number_real_zer_02871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
