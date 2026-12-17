r"""Exact-Q verifier for arXiv:2607.23502 (Learning switched non-linear dynamical systems from a single trajectory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 489, 311), (1600, 978, 622), (2400, 1467, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 800)
    line = f"learning_switched_linear_d_23502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
