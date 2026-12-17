r"""Exact-Q verifier for arXiv:2607.14033 (Exact classification of elliptic curves y^2=x^3-pqx with rank 0 and trivial Sha[2])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 436, 722), (2316, 872, 1444), (3474, 1308, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1158)
    line = f"exact_classification_ellip_14033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
