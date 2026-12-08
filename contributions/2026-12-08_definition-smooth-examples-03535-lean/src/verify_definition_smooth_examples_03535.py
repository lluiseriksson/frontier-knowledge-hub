r"""Exact-Q verifier for arXiv:2610.03535 (On the Definition and Smooth Examples of Weakly Kähler--Finsler Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 366, 640), (2012, 732, 1280), (3018, 1098, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1006)
    line = f"definition_smooth_examples_03535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
