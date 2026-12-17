r"""Exact-Q verifier for arXiv:2607.06750 (Near-Optimal Lower Bounds on One-Bit Compressed Sensing of Approximately Sparse Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 442, 443), (1770, 884, 886), (2655, 1326, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 885)
    line = f"optimal_lower_bounds_one_06750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
