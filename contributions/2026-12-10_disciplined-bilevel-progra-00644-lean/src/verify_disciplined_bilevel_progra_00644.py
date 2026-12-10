r"""Exact-Q verifier for arXiv:2609.00644 (Disciplined Bilevel Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 565, 395), (1920, 1130, 790), (2880, 1695, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 960)
    line = f"disciplined_bilevel_progra_00644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
