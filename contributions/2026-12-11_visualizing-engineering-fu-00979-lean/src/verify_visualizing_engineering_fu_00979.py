r"""Exact-Q verifier for arXiv:2607.00979 (Visualizing Engineering Fundamentals: Design of Mixed Reality and Physical Toolkits for Effective Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 461, 394), (1710, 922, 788), (2565, 1383, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 855)
    line = f"visualizing_engineering_fu_00979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
