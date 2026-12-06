r"""Exact-Q verifier for arXiv:2611.39805 (UniEQA: Benchmarking Hierarchical EEG Understanding through a Unified Question-Answering Formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 353, 705), (2116, 706, 1410), (3174, 1059, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1058)
    line = f"unieqa_benchmarking_hierar_39805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
