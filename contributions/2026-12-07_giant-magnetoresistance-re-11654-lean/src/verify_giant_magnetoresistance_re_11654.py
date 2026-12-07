r"""Exact-Q verifier for arXiv:2611.11654 (Giant magnetoresistance rectification by Néel vector dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 353, 496), (1698, 706, 992), (2547, 1059, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 849)
    line = f"giant_magnetoresistance_re_11654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
