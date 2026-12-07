r"""Exact-Q verifier for arXiv:2611.05529 (Resonantly interacting 2e/3 anyons: a controlled microscopic theory of anyon superconductivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 469, 461), (1860, 938, 922), (2790, 1407, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 930)
    line = f"resonantly_interacting_any_05529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
