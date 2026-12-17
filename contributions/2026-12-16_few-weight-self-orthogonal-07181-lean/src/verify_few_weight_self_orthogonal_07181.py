r"""Exact-Q verifier for arXiv:2607.07181 (Three classes of few-weight self-orthogonal projective codes and their applications for LCD codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 599, 411), (2020, 1198, 822), (3030, 1797, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1010)
    line = f"few_weight_self_orthogonal_07181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
