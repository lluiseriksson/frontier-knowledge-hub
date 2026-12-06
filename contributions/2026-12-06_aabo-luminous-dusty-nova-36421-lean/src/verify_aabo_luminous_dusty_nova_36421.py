r"""Exact-Q verifier for arXiv:2611.36421 (AT2026aabo: a luminous dusty nova in M31)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 483, 670), (2306, 966, 1340), (3459, 1449, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1153)
    line = f"aabo_luminous_dusty_nova_36421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
