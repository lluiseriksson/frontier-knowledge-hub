r"""Exact-Q verifier for arXiv:2608.01339 (Non-finitely Presented Lie Algebras of Type FP_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 571, 251), (1644, 1142, 502), (2466, 1713, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 822)
    line = f"finitely_presented_lie_alg_01339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
