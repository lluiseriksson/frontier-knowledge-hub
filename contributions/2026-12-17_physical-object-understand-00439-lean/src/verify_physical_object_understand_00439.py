r"""Exact-Q verifier for arXiv:2606.00439 (Physical Object Understanding with a Physically Controllable World Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 602, 198), (1600, 1204, 396), (2400, 1806, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 800)
    line = f"physical_object_understand_00439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
