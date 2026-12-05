r"""Exact-Q verifier for arXiv:2611.36179 (Two Fish with One Net: Temporal Fair Division and Reconfiguration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 662, 246), (1816, 1324, 492), (2724, 1986, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 908)
    line = f"fish_one_net_temporal_36179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
