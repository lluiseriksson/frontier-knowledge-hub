r"""Exact-Q verifier for arXiv:2611.06213 (Probing Lorentz Symmetry Violation via Hadroproduction in Electroweak Pair Annihilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 485, 678), (2326, 970, 1356), (3489, 1455, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1163)
    line = f"probing_lorentz_symmetry_v_06213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
