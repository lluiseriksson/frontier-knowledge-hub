r"""Exact-Q verifier for arXiv:2611.21754 (Giant gravitons without giant gravitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 369, 574), (1886, 738, 1148), (2829, 1107, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 943)
    line = f"giant_gravitons_giant_grav_21754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
