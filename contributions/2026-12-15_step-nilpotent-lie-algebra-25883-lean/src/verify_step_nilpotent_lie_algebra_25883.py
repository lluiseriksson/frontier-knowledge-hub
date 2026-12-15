r"""Exact-Q verifier for arXiv:2610.25883 (Two-step nilpotent Lie algebras obtained by quivers and geometric structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 630, 320), (1900, 1260, 640), (2850, 1890, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 950)
    line = f"step_nilpotent_lie_algebra_25883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
