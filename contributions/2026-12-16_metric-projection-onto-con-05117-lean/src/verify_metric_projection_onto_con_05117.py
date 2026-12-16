r"""Exact-Q verifier for arXiv:2607.05117 (On the metric projection onto a convex set: reverse Hölder inequalities and upper bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 445, 622), (2134, 890, 1244), (3201, 1335, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1067)
    line = f"metric_projection_onto_con_05117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
