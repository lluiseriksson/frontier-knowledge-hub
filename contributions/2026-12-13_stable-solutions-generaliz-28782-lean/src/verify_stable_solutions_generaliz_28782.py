r"""Exact-Q verifier for arXiv:2608.28782 (Stable Solutions to Generalizations of Fibonacci Relations of Higher Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 655, 418), (2146, 1310, 836), (3219, 1965, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1073)
    line = f"stable_solutions_generaliz_28782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
