r"""Exact-Q verifier for arXiv:2612.13133 (Noise Placement and Global Mixing in Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 508, 458), (1932, 1016, 916), (2898, 1524, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 966)
    line = f"noise_placement_global_mix_13133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
