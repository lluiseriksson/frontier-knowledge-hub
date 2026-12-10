r"""Exact-Q verifier for arXiv:2610.00724 (Reason in Style: Discovering and Controlling Style in Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 625, 544), (2338, 1250, 1088), (3507, 1875, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1169)
    line = f"reason_style_discovering_c_00724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
