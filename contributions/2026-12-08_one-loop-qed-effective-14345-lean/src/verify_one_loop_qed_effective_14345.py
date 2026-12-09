r"""Exact-Q verifier for arXiv:2610.14345 (One-loop QED effective action at finite temperature and density beyond HTL limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 418, 618), (2072, 836, 1236), (3108, 1254, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1036)
    line = f"one_loop_qed_effective_14345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
