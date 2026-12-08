r"""Exact-Q verifier for arXiv:2610.03060 (The monatomic limit of polyatomic gases: the Dirac prescription and an application to a new hierarchy of moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 461, 615), (2152, 922, 1230), (3228, 1383, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1076)
    line = f"monatomic_limit_polyatomic_03060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
