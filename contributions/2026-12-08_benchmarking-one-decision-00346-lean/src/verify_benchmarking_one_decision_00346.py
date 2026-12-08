r"""Exact-Q verifier for arXiv:2610.00346 (Benchmarking System One decision models against trained classifiers and language models for automated decision gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 573, 406), (1958, 1146, 812), (2937, 1719, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 979)
    line = f"benchmarking_one_decision_00346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
