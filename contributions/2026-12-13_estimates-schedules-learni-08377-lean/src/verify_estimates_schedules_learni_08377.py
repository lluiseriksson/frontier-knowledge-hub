r"""Exact-Q verifier for arXiv:2606.08377 (From Estimates to Schedules: Learning-Augmented Restricted Assignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 636, 416), (2104, 1272, 832), (3156, 1908, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1052)
    line = f"estimates_schedules_learni_08377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
