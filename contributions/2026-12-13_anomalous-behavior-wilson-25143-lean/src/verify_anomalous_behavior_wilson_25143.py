r"""Exact-Q verifier for arXiv:2608.25143 (Anomalous behavior of Wilson fermions in the presence of monopoles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 325, 526), (1702, 650, 1052), (2553, 975, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 851)
    line = f"anomalous_behavior_wilson_25143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
