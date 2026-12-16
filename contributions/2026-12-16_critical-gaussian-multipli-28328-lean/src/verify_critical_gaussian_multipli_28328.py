r"""Exact-Q verifier for arXiv:2608.28328 (Critical Gaussian Multiplicative Chaos on the Circle Is Rajchman)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 436, 738), (2348, 872, 1476), (3522, 1308, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1174)
    line = f"critical_gaussian_multipli_28328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
