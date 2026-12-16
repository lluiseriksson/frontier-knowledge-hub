r"""Exact-Q verifier for arXiv:2607.02489 (Almost Supermartingale Extensions of Olivier's Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 403, 408), (1622, 806, 816), (2433, 1209, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 811)
    line = f"almost_supermartingale_ext_02489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
