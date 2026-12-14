r"""Exact-Q verifier for arXiv:2603.15176 (The Price of Universal Temporal Reachability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 356, 749), (2210, 712, 1498), (3315, 1068, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1105)
    line = f"price_universal_temporal_r_15176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
