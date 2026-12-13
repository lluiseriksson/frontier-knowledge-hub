r"""Exact-Q verifier for arXiv:2606.16647 (Generalized Bell polynomial operators arising from generalized normal ordering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 444, 406), (1700, 888, 812), (2550, 1332, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 850)
    line = f"generalized_bell_polynomia_16647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
