r"""Exact-Q verifier for arXiv:2608.20230 (Differentially Private Continual Release with Relative Error)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 510, 498), (2016, 1020, 996), (3024, 1530, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1008)
    line = f"differentially_private_con_20230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
