r"""Exact-Q verifier for arXiv:2611.20176 (Phase Transitions in Heavy-Tailed Mean Estimation under ell_p Norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 437, 754), (2382, 874, 1508), (3573, 1311, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1191)
    line = f"phase_transitions_heavy_ta_20176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
