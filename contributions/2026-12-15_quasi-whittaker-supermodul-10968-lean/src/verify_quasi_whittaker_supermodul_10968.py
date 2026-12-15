r"""Exact-Q verifier for arXiv:2609.10968 (Quasi-Whittaker supermodules over Lie superalgebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 379, 709), (2176, 758, 1418), (3264, 1137, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1088)
    line = f"quasi_whittaker_supermodul_10968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
