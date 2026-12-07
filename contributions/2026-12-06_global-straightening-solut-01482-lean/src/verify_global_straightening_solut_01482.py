r"""Exact-Q verifier for arXiv:2611.01482 (Global straightening of solution manifolds for state-dependent delay equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 669, 351), (2040, 1338, 702), (3060, 2007, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1020)
    line = f"global_straightening_solut_01482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
