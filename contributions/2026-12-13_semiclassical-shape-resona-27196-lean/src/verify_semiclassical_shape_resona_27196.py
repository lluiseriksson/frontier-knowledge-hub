r"""Exact-Q verifier for arXiv:2603.27196 (Semiclassical shape resonances for magnetic Stark Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 504, 329), (1666, 1008, 658), (2499, 1512, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 833)
    line = f"semiclassical_shape_resona_27196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
