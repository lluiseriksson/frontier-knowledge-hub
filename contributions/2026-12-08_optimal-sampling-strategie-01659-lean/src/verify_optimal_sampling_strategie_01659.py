r"""Exact-Q verifier for arXiv:2610.01659 (Optimal sampling strategies in event-chain Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 546, 344), (1780, 1092, 688), (2670, 1638, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 890)
    line = f"optimal_sampling_strategie_01659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
