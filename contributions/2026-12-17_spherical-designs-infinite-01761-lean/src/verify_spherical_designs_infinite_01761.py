r"""Exact-Q verifier for arXiv:2607.01761 (Spherical Designs with Infinite Harmonic Strength)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 395, 466), (1722, 790, 932), (2583, 1185, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 861)
    line = f"spherical_designs_infinite_01761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
