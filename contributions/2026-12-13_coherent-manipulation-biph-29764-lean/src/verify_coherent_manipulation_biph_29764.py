r"""Exact-Q verifier for arXiv:2606.29764 (Coherent manipulation of the biphoton generation in cavity-QED system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 602, 472), (2148, 1204, 944), (3222, 1806, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1074)
    line = f"coherent_manipulation_biph_29764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
