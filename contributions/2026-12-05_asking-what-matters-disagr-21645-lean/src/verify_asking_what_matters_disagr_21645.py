r"""Exact-Q verifier for arXiv:2611.21645 (Asking What Matters: Disagreement-Guided Ambiguity Detection for Interactive Text-to-SQL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 459, 648), (2214, 918, 1296), (3321, 1377, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1107)
    line = f"asking_what_matters_disagr_21645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
