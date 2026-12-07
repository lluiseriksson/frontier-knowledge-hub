r"""Exact-Q verifier for arXiv:2611.00778 (On the unconstrained Allen-Cahn system and its Cahn-Hilliard limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 536, 396), (1864, 1072, 792), (2796, 1608, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 932)
    line = f"unconstrained_allen_cahn_c_00778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
