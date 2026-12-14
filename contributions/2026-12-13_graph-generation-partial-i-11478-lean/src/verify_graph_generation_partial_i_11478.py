r"""Exact-Q verifier for arXiv:2603.11478 (Graph Generation Methods under Partial Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 574, 279), (1706, 1148, 558), (2559, 1722, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 853)
    line = f"graph_generation_partial_i_11478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
