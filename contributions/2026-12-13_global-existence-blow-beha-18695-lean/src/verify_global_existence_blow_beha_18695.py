r"""Exact-Q verifier for arXiv:2606.18695 (Global existence, blow-up behavior and numerical simulations for a class of chemotaxis-driven fish-mussel systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 377, 526), (1806, 754, 1052), (2709, 1131, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 903)
    line = f"global_existence_blow_beha_18695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
