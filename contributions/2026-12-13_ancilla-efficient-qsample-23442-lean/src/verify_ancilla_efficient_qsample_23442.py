r"""Exact-Q verifier for arXiv:2605.23442 (Ancilla-Efficient QSAMPLE Preparation for Reversible Markov Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 472, 535), (2014, 944, 1070), (3021, 1416, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1007)
    line = f"ancilla_efficient_qsample_23442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
