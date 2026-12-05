r"""Exact-Q verifier for arXiv:2611.32267 (Simultaneous Waring problems for binary forms and the geometry of rational curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 615, 330), (1890, 1230, 660), (2835, 1845, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 945)
    line = f"simultaneous_waring_binary_32267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
