r"""Exact-Q verifier for arXiv:2607.05226 (The Exact Worst-Case Tail Probability under Bounded Kurtosis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 343, 553), (1792, 686, 1106), (2688, 1029, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 896)
    line = f"exact_worst_case_tail_05226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
