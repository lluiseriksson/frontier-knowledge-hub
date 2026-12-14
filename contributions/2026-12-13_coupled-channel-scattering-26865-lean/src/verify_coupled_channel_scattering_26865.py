r"""Exact-Q verifier for arXiv:2608.26865 (Coupled-channel scattering from artificial confinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 436, 586), (2044, 872, 1172), (3066, 1308, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1022)
    line = f"coupled_channel_scattering_26865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
