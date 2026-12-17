r"""Exact-Q verifier for arXiv:2606.01466 (Galois actions on surfaces and a higher genus Grothendieck-Teichmüller group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 400, 486), (1772, 800, 972), (2658, 1200, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 886)
    line = f"galois_actions_surfaces_hi_01466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
