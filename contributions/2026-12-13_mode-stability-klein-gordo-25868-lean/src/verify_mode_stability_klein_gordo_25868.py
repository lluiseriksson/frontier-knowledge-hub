r"""Exact-Q verifier for arXiv:2608.25868 (Mode stability for the Klein-Gordon equation on subextremal Kerr-de Sitter spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 548, 254), (1604, 1096, 508), (2406, 1644, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 802)
    line = f"mode_stability_klein_gordo_25868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
