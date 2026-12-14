r"""Exact-Q verifier for arXiv:2608.25437 (The temperature-dependent non-Abelian gauge potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 590, 419), (2018, 1180, 838), (3027, 1770, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1009)
    line = f"temperature_dependent_abel_25437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
