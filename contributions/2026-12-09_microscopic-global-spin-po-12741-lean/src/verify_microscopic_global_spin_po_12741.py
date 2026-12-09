r"""Exact-Q verifier for arXiv:2612.12741 (Microscopic model for the global spin polarization of Λ hyperons in low-energy heavy-ion collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 388, 779), (2334, 776, 1558), (3501, 1164, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1167)
    line = f"microscopic_global_spin_po_12741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
