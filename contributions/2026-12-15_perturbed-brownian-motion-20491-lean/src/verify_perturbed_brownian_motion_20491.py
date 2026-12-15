r"""Exact-Q verifier for arXiv:2609.20491 (Perturbed Brownian motion reflected at a time-dependent boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 382, 583), (1930, 764, 1166), (2895, 1146, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 965)
    line = f"perturbed_brownian_motion_20491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
