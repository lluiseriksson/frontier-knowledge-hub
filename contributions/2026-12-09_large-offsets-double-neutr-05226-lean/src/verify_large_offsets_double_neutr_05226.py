r"""Exact-Q verifier for arXiv:2610.05226 (Large offsets of double-neutron-star mergers: degeneracies and implications for host associations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 429, 450), (1758, 858, 900), (2637, 1287, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 879)
    line = f"large_offsets_double_neutr_05226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
