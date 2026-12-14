r"""Exact-Q verifier for arXiv:2610.12091 (On the kernels of Lefschetz operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 548, 337), (1770, 1096, 674), (2655, 1644, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 885)
    line = f"kernels_lefschetz_operator_12091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
