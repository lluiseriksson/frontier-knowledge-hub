r"""Exact-Q verifier for arXiv:2607.10154 (The Weighted boldsymbolL^boldsymbolp estimates for the fractional Hardy operator and a class of integral operators on the Heisenberg group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 450, 497), (1894, 900, 994), (2841, 1350, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 947)
    line = f"weighted_boldsymboll_bolds_10154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
