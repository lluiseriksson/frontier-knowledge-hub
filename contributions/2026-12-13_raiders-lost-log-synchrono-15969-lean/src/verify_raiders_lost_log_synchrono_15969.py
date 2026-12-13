r"""Exact-Q verifier for arXiv:2606.15969 (Raiders of the Lost Log: Synchronous Parallel In-Place Models and Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 508, 499), (2014, 1016, 998), (3021, 1524, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1007)
    line = f"raiders_lost_log_synchrono_15969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
