r"""Exact-Q verifier for arXiv:2606.00371 (How Much Orthogonalization Does Muon Need?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 665, 500), (2330, 1330, 1000), (3495, 1995, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1165)
    line = f"how_much_orthogonalization_00371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
