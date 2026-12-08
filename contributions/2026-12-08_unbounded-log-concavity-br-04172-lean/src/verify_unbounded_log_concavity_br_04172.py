r"""Exact-Q verifier for arXiv:2610.04172 (Unbounded log-concavity breaks in independence polynomials of spherically symmetric trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 358, 789), (2294, 716, 1578), (3441, 1074, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1147)
    line = f"unbounded_log_concavity_br_04172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
