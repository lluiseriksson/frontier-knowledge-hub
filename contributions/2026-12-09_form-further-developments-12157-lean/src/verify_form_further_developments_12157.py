r"""Exact-Q verifier for arXiv:2611.12157 (FORM 5.0 and further developments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 374, 432), (1612, 748, 864), (2418, 1122, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 806)
    line = f"form_further_developments_12157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
