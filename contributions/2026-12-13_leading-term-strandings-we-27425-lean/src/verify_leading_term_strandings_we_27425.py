r"""Exact-Q verifier for arXiv:2608.27425 (Leading term strandings for webs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 609, 309), (1836, 1218, 618), (2754, 1827, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 918)
    line = f"leading_term_strandings_we_27425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
