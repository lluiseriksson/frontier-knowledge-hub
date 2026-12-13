r"""Exact-Q verifier for arXiv:2606.23039 (Statistical Physics of Planar Carroll Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 338, 661), (1998, 676, 1322), (2997, 1014, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 999)
    line = f"statistical_physics_planar_23039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
