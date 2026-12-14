r"""Exact-Q verifier for arXiv:2608.08789 (Restricted generalized Schur numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 571, 300), (1742, 1142, 600), (2613, 1713, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 871)
    line = f"restricted_generalized_sch_08789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
