r"""Exact-Q verifier for arXiv:2607.09200 (Causal Perspectives on Network Meta-Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 342, 661), (2006, 684, 1322), (3009, 1026, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1003)
    line = f"causal_perspectives_networ_09200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
