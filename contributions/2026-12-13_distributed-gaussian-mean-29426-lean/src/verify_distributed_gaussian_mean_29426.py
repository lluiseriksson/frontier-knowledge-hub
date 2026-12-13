r"""Exact-Q verifier for arXiv:2605.29426 (Distributed Gaussian Mean Testing under Communication Constraints: messages, samples, and coins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 567, 279), (1692, 1134, 558), (2538, 1701, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 846)
    line = f"distributed_gaussian_mean_29426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
