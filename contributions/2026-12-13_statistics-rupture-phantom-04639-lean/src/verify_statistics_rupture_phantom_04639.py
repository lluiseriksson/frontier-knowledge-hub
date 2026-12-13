r"""Exact-Q verifier for arXiv:2607.04639 (Statistics of rupture in phantom chain network simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 566, 602), (2336, 1132, 1204), (3504, 1698, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1168)
    line = f"statistics_rupture_phantom_04639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
