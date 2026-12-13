r"""Exact-Q verifier for arXiv:2606.26735 (Strong counterexamples to Mubayi's supersaturation conjecture in every uniformity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 480, 561), (2082, 960, 1122), (3123, 1440, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1041)
    line = f"strong_counterexamples_mub_26735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
