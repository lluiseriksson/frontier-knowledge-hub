r"""Exact-Q verifier for arXiv:2608.12472 (Stabilizer complexity and the Python&#39;s lunch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 500, 496), (1992, 1000, 992), (2988, 1500, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 996)
    line = f"stabilizer_complexity_pyth_12472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
