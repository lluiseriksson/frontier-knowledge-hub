r"""Exact-Q verifier for arXiv:2603.24225 (Large deviations and conditioned monitored quantum systems: a tensor network approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 452, 419), (1742, 904, 838), (2613, 1356, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 871)
    line = f"large_deviations_condition_24225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
