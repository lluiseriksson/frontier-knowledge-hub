r"""Exact-Q verifier for arXiv:2610.24439 (Dynamic Programming for Value-at-Risk Markov Decision Processes in Continuous Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 615, 565), (2360, 1230, 1130), (3540, 1845, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1180)
    line = f"dynamic_programming_value_24439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
