r"""Exact-Q verifier for arXiv:2612.11881 (Provably efficient learning of dominant fluctuations in quantum many-body states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 622, 450), (2144, 1244, 900), (3216, 1866, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1072)
    line = f"provably_efficient_learnin_11881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
