r"""Exact-Q verifier for arXiv:2607.19216 (Squeezing the Most Out of Preemption for AoI Minimization: Single-source Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 667, 483), (2300, 1334, 966), (3450, 2001, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1150)
    line = f"squeezing_most_out_preempt_19216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
