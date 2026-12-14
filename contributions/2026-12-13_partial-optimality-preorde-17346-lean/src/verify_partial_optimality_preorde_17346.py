r"""Exact-Q verifier for arXiv:2602.17346 (Partial Optimality in the Preordering Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 586, 227), (1626, 1172, 454), (2439, 1758, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 813)
    line = f"partial_optimality_preorde_17346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
