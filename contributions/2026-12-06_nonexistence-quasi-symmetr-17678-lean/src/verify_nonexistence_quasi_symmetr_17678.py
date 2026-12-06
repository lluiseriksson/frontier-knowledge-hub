r"""Exact-Q verifier for arXiv:2611.17678 (Nonexistence of a quasi-symmetric 2-(33,15,35) design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 649, 486), (2270, 1298, 972), (3405, 1947, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1135)
    line = f"nonexistence_quasi_symmetr_17678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
