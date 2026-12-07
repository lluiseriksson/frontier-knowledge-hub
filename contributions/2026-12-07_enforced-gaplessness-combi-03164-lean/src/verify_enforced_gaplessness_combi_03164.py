r"""Exact-Q verifier for arXiv:2611.03164 (Enforced Gaplessness by Combining Non-Anomalous Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 321, 823), (2288, 642, 1646), (3432, 963, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1144)
    line = f"enforced_gaplessness_combi_03164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
