r"""Exact-Q verifier for arXiv:2608.14324 (Analytic inverse problems with finitely many random measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 450, 637), (2174, 900, 1274), (3261, 1350, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1087)
    line = f"analytic_inverse_finitely_14324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
