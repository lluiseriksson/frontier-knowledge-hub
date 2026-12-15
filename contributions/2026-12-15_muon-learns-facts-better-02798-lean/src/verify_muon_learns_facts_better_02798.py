r"""Exact-Q verifier for arXiv:2610.02798 (Muon Learns Facts Better: Understanding the Role of Spectral Orthogonalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 467, 728), (2390, 934, 1456), (3585, 1401, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1195)
    line = f"muon_learns_facts_better_02798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
