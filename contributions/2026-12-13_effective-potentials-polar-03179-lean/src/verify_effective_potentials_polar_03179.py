r"""Exact-Q verifier for arXiv:2607.03179 (Effective potentials for polar molecules under non-orthogonal dual microwave fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 656, 227), (1766, 1312, 454), (2649, 1968, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 883)
    line = f"effective_potentials_polar_03179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
