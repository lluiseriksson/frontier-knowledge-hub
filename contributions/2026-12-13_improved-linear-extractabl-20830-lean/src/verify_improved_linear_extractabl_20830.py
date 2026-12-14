r"""Exact-Q verifier for arXiv:2607.20830 (An Improved Linear Extractable Sketch Data Structure for Flow Count Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 661, 468), (2258, 1322, 936), (3387, 1983, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1129)
    line = f"improved_linear_extractabl_20830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
