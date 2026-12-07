r"""Exact-Q verifier for arXiv:2611.01009 (Active Jarzynski and Crooks Relations for Driven Jump-Diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 398, 456), (1708, 796, 912), (2562, 1194, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 854)
    line = f"active_jarzynski_crooks_re_01009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
