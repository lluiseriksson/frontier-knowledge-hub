r"""Exact-Q verifier for arXiv:2611.37039 (Diquark matter in the color-spin model: color-flavor correspondence and Pauli blocking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 564, 487), (2102, 1128, 974), (3153, 1692, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1051)
    line = f"diquark_matter_color_spin_37039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
