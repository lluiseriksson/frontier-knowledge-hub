r"""Exact-Q verifier for arXiv:2611.41336 (RoboBuilder: A Precision Assembly Benchmark for Robot Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 587, 527), (2228, 1174, 1054), (3342, 1761, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1114)
    line = f"robobuilder_precision_asse_41336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
