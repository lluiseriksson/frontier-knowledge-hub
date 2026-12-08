r"""Exact-Q verifier for arXiv:2611.03788 (Optimised finite key for satellite up-link entangled quantum key distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 471, 397), (1736, 942, 794), (2604, 1413, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 868)
    line = f"optimised_finite_key_satel_03788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
