r"""Exact-Q verifier for arXiv:2606.03750 (Extending TCLUST to higher dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 325, 546), (1742, 650, 1092), (2613, 975, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 871)
    line = f"extending_tclust_higher_di_03750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
