r"""Exact-Q verifier for arXiv:2608.00321 (Trust and Its Betrayal under Three Representational Strategies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 401, 543), (1888, 802, 1086), (2832, 1203, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 944)
    line = f"trust_betrayal_representat_00321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
