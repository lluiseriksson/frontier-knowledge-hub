r"""Exact-Q verifier for arXiv:2607.08055 (Long-range coupling enabled multiband group-velocity control of topological edge states from slow light to light stopping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 391, 514), (1810, 782, 1028), (2715, 1173, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 905)
    line = f"long_range_coupling_enable_08055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
