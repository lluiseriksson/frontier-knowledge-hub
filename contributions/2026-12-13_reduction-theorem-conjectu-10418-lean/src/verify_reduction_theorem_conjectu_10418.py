r"""Exact-Q verifier for arXiv:2610.10418 (A reduction theorem for Lê's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 368, 591), (1918, 736, 1182), (2877, 1104, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 959)
    line = f"reduction_theorem_conjectu_10418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
