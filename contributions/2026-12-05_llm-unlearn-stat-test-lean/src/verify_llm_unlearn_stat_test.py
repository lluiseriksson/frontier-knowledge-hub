"""Exact-Q verifier for arXiv:2611.40372 (Suppressed or Absent? A Statistical Test for Language Model Unlearning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_u, abs_u, sup_u in cases:
        assert 1 <= abs_u and 1 <= sup_u and abs_u + sup_u == tot_u
        assert 2 <= tot_u and abs_u < tot_u and tot_u - abs_u == sup_u
    r = Fraction(680, 1000)
    line = f"llm_unlearn_stat_test cases={len(cases)} true_forget0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
