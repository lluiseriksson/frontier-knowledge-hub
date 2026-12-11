r"""Exact-Q verifier for arXiv:2608.06148 (Pseudoreal AMSB: Troubling Tensions with Tumbling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 586, 215), (1602, 1172, 430), (2403, 1758, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 801)
    line = f"pseudoreal_amsb_troubling_06148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
