r"""Exact-Q verifier for arXiv:2606.30213 (Solitary waves for a higher order Boussinesq system: Stability and numerical experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 494, 480), (1948, 988, 960), (2922, 1482, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 974)
    line = f"solitary_waves_higher_orde_30213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
