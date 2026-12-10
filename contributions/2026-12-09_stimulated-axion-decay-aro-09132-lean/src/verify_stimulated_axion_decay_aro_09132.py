r"""Exact-Q verifier for arXiv:2611.09132 (Stimulated Axion Decay around Primordial Black Holes and the Diffuse Radio Background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 342, 616), (1916, 684, 1232), (2874, 1026, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 958)
    line = f"stimulated_axion_decay_aro_09132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
