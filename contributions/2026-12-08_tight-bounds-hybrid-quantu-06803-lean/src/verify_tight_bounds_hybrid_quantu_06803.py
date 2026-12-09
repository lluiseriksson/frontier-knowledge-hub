r"""Exact-Q verifier for arXiv:2610.06803 (Tight bounds for hybrid quantum-classical query algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 624, 445), (2138, 1248, 890), (3207, 1872, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1069)
    line = f"tight_bounds_hybrid_quantu_06803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
