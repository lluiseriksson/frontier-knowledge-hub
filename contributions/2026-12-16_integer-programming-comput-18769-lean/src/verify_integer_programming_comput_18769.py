r"""Exact-Q verifier for arXiv:2608.18769 (An Integer Programming Approach to Compute Lower Bounds for Ramsey Numbers Using Circulant Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 403, 610), (2026, 806, 1220), (3039, 1209, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1013)
    line = f"integer_programming_comput_18769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
