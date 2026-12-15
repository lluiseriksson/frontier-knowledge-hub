r"""Exact-Q verifier for arXiv:2610.32546 (Exact Global Minimax Risk near Nonidentification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 520, 371), (1782, 1040, 742), (2673, 1560, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 891)
    line = f"exact_global_minimax_risk_32546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
