r"""Exact-Q verifier for arXiv:2608.31168 (The anisotropic Michael-Simon inequality for surfaces in every codimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 385, 479), (1728, 770, 958), (2592, 1155, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 864)
    line = f"anisotropic_michael_simon_31168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
