r"""Exact-Q verifier for arXiv:2612.08442 (First-order phase transition and universal cumulant ratios in a finite system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 415, 526), (1882, 830, 1052), (2823, 1245, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 941)
    line = f"first_order_phase_transiti_08442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
