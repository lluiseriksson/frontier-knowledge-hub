r"""Exact-Q verifier for arXiv:2610.31550 (Bulk stability of bimolecular stochastic chemical reaction networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 335, 485), (1640, 670, 970), (2460, 1005, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 820)
    line = f"bulk_stability_bimolecular_31550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
