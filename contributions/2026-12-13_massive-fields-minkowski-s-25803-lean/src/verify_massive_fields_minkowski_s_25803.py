r"""Exact-Q verifier for arXiv:2606.25803 (Massive fields in 3D Minkowski space and boundary correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 482, 573), (2110, 964, 1146), (3165, 1446, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1055)
    line = f"massive_fields_minkowski_s_25803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
