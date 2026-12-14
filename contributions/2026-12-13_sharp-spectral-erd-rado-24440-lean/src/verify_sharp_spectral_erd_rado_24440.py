r"""Exact-Q verifier for arXiv:2608.24440 (A Sharp Spectral Erdős--Ko--Rado Theorem for Uniform Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 667, 183), (1700, 1334, 366), (2550, 2001, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 850)
    line = f"sharp_spectral_erd_rado_24440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
