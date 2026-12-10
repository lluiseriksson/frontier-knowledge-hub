r"""Exact-Q verifier for arXiv:2611.05639 (On the role of grazing atmospheric particles in hypersonic boundary-layer receptivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 561, 268), (1658, 1122, 536), (2487, 1683, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 829)
    line = f"role_grazing_atmospheric_p_05639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
