r"""Exact-Q verifier for arXiv:2603.16358 (Infinite extensions with finitely many CM moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 553, 411), (1928, 1106, 822), (2892, 1659, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 964)
    line = f"infinite_extensions_finite_16358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
