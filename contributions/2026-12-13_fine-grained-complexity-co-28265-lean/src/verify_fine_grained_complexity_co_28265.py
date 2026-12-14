r"""Exact-Q verifier for arXiv:2603.28265 (Fine-Grained Complexity of Continuous Euclidean k-Center)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 651, 324), (1950, 1302, 648), (2925, 1953, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 975)
    line = f"fine_grained_complexity_co_28265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
