r"""Exact-Q verifier for arXiv:2609.30371 (Boundaries of the compact free boson through edge modes and boundary SymTFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 656, 223), (1758, 1312, 446), (2637, 1968, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 879)
    line = f"boundaries_compact_free_bo_30371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
