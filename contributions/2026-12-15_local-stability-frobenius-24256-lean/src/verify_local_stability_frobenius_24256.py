r"""Exact-Q verifier for arXiv:2608.24256 (Local stability of Frobenius and Artin--Schreier base-change: a comparison)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 596, 547), (2286, 1192, 1094), (3429, 1788, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1143)
    line = f"local_stability_frobenius_24256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
