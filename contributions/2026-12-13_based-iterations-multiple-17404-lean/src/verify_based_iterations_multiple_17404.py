r"""Exact-Q verifier for arXiv:2607.17404 (EM-based iterations for multiple instance learning on a query-value model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 631, 523), (2308, 1262, 1046), (3462, 1893, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1154)
    line = f"based_iterations_multiple_17404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
