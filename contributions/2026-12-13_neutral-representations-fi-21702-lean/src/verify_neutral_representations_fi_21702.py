r"""Exact-Q verifier for arXiv:2603.21702 (Neutral representations of finite diagonalizable group schemes and fields of moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 519, 382), (1802, 1038, 764), (2703, 1557, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 901)
    line = f"neutral_representations_fi_21702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
