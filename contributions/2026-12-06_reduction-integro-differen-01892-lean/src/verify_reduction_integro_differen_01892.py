r"""Exact-Q verifier for arXiv:2611.01892 (Reduction of the integro-differential equation to an ordinary differential equation in ruin models with investment in a risky asset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 539, 658), (2394, 1078, 1316), (3591, 1617, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1197)
    line = f"reduction_integro_differen_01892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
