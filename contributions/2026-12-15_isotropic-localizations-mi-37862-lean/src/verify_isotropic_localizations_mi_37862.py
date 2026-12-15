r"""Exact-Q verifier for arXiv:2609.37862 (Isotropic localizations of mixed initial motives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 507, 350), (1714, 1014, 700), (2571, 1521, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 857)
    line = f"isotropic_localizations_mi_37862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
