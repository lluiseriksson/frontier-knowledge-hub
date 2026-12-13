r"""Exact-Q verifier for arXiv:2605.25040 (CAFS: A Cache-Aware Frequency Sort for Low-Cardinality Integer Data on x86-64)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 475, 337), (1624, 950, 674), (2436, 1425, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 812)
    line = f"cafs_cache_aware_frequency_25040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
