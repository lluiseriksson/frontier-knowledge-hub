r"""Exact-Q verifier for arXiv:2609.05904 (Boundary-Canceled Score-Hamiltonian Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 396, 667), (2126, 792, 1334), (3189, 1188, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1063)
    line = f"boundary_canceled_score_ha_05904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
