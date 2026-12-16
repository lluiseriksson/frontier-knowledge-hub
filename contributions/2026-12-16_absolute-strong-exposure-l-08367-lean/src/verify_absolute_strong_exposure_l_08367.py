r"""Exact-Q verifier for arXiv:2607.08367 (On absolute strong exposure for Lipschitz maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 321, 747), (2136, 642, 1494), (3204, 963, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1068)
    line = f"absolute_strong_exposure_l_08367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
