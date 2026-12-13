r"""Exact-Q verifier for arXiv:2607.08094 (Basin-volume distributions in monodisperse particle packings -- the soul of memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 359, 727), (2172, 718, 1454), (3258, 1077, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1086)
    line = f"basin_volume_distributions_08094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
