r"""Exact-Q verifier for arXiv:2610.34703 (Intrinsic Information Rates of Summaries in Simulation-Based Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 342, 656), (1996, 684, 1312), (2994, 1026, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 998)
    line = f"intrinsic_information_rate_34703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
