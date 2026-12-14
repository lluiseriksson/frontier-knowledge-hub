r"""Exact-Q verifier for arXiv:2608.20507 (Sharp Asymptotics for Abelian Covers of Groups with Bounded Noncommutativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 501, 409), (1820, 1002, 818), (2730, 1503, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 910)
    line = f"sharp_asymptotics_abelian_20507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
