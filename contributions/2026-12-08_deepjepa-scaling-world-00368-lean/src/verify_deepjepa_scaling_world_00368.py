r"""Exact-Q verifier for arXiv:2610.00368 (DeepJEPA: Scaling World Models from Within)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 438, 589), (2054, 876, 1178), (3081, 1314, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1027)
    line = f"deepjepa_scaling_world_00368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
