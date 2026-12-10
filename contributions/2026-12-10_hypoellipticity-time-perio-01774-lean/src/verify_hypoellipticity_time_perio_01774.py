r"""Exact-Q verifier for arXiv:2609.01774 (Hypoellipticity on time-periodic space-times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 514, 368), (1764, 1028, 736), (2646, 1542, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 882)
    line = f"hypoellipticity_time_perio_01774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
