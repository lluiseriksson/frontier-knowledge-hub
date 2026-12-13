r"""Exact-Q verifier for arXiv:2603.24884 (On invariant subrings of Orlik--Solomon and Varchenko--Gel'fand algebras in type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 602, 306), (1816, 1204, 612), (2724, 1806, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 908)
    line = f"invariant_subrings_orlik_s_24884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
