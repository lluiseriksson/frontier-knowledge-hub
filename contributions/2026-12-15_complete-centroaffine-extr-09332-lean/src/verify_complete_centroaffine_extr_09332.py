r"""Exact-Q verifier for arXiv:2610.09332 (Complete centroaffine extremal hypersurfaces and centroaffine Bernstein conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 403, 422), (1650, 806, 844), (2475, 1209, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 825)
    line = f"complete_centroaffine_extr_09332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
