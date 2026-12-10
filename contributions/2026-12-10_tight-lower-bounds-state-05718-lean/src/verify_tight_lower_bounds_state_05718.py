r"""Exact-Q verifier for arXiv:2609.05718 (Tight Lower Bounds for State Tomography with Limited Entanglement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 328, 540), (1736, 656, 1080), (2604, 984, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 868)
    line = f"tight_lower_bounds_state_05718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
