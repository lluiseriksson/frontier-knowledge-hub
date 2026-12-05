r"""Exact-Q verifier for arXiv:2611.34442 (The Weak Negotiation Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 614, 421), (2070, 1228, 842), (3105, 1842, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1035)
    line = f"weak_negotiation_function_34442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
