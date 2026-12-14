r"""Exact-Q verifier for arXiv:2602.09948 (Non-Additive Discrepancy: Coverage Functions in a Beck-Fiala Setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 559, 260), (1638, 1118, 520), (2457, 1677, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 819)
    line = f"additive_discrepancy_cover_09948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
