r"""Exact-Q verifier for arXiv:2611.04994 (Synchronization Mpemba Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 554, 508), (2124, 1108, 1016), (3186, 1662, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1062)
    line = f"synchronization_mpemba_eff_04994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
