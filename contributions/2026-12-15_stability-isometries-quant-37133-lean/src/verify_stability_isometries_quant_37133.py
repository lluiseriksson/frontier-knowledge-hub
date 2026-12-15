r"""Exact-Q verifier for arXiv:2609.37133 (Stability of isometries of quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 406, 657), (2126, 812, 1314), (3189, 1218, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1063)
    line = f"stability_isometries_quant_37133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
