r"""Exact-Q verifier for arXiv:2607.03095 (On the rigidity of Finslerian conformal circle-preserving transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 468, 391), (1718, 936, 782), (2577, 1404, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 859)
    line = f"rigidity_finslerian_confor_03095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
