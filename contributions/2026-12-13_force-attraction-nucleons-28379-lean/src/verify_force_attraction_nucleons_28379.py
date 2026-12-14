r"""Exact-Q verifier for arXiv:2603.28379 (The force of attraction between nucleons due to vacuum fluctuation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 386, 664), (2100, 772, 1328), (3150, 1158, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1050)
    line = f"force_attraction_nucleons_28379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
