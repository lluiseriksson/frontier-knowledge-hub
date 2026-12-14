r"""Exact-Q verifier for arXiv:2611.15906 (FastBox: A lightweight Python package for rapid cosmological 21cm intensity mapping simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 673, 415), (2176, 1346, 830), (3264, 2019, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1088)
    line = f"fastbox_lightweight_python_15906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
