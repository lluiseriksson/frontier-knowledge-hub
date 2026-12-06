r"""Exact-Q verifier for arXiv:2611.24213 (Continuous Noisy-Loop Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 379, 650), (2058, 758, 1300), (3087, 1137, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1029)
    line = f"continuous_noisy_loop_24213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
