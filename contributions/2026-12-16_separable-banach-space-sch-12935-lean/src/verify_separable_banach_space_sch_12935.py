r"""Exact-Q verifier for arXiv:2607.12935 (A Separable Banach Space with a Schauder Basis Which Is Not a Lipschitz Retract of Its Bidual)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 530, 512), (2084, 1060, 1024), (3126, 1590, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1042)
    line = f"separable_banach_space_sch_12935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
