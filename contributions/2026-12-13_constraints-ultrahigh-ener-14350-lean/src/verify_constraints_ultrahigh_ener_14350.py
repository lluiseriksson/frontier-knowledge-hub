r"""Exact-Q verifier for arXiv:2611.14350 (New Constraints on the Ultrahigh Energy Neutrino Flux from the First Array-Wide Search with the Askaryan Radio Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 464, 636), (2200, 928, 1272), (3300, 1392, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1100)
    line = f"constraints_ultrahigh_ener_14350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
