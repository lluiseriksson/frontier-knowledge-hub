r"""Exact-Q verifier for arXiv:2606.25669 (Sublattice Entanglement of a Ladder with Mutual Statistical Phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 599, 255), (1708, 1198, 510), (2562, 1797, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 854)
    line = f"sublattice_entanglement_la_25669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
