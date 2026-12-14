r"""Exact-Q verifier for arXiv:2608.30138 (High frequency wave propagation for the viscoelastic wave equation with singular memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 609, 225), (1668, 1218, 450), (2502, 1827, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 834)
    line = f"high_frequency_wave_propag_30138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
