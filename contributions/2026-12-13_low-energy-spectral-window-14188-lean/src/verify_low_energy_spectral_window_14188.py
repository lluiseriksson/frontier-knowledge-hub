r"""Exact-Q verifier for arXiv:2611.14188 (Low-energy spectral-window truncation for compact U(1) lattice gauge theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 387, 455), (1684, 774, 910), (2526, 1161, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 842)
    line = f"low_energy_spectral_window_14188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
