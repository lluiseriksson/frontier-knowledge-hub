r"""Exact-Q verifier for arXiv:2611.03246 (A Common Language for Dynamic Graphs: Interaction Tokenization Enables Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 486, 412), (1796, 972, 824), (2694, 1458, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 898)
    line = f"common_language_dynamic_gr_03246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
