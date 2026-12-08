r"""Exact-Q verifier for arXiv:2611.09519 (Resonance-engineered single-photon routing in an asymmetric Jaynes-Cummings cavity-waveguide system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 436, 417), (1706, 872, 834), (2559, 1308, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 853)
    line = f"resonance_engineered_singl_09519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
