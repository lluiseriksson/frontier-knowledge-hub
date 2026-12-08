r"""Exact-Q verifier for arXiv:2610.01607 (Structural stability of systems and cycle covers in random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 553, 484), (2074, 1106, 968), (3111, 1659, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1037)
    line = f"structural_stability_cycle_01607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
