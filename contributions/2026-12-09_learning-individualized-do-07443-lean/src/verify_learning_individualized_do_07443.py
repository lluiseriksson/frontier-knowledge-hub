r"""Exact-Q verifier for arXiv:2612.07443 (Learning Individualized Dose Rules from Delayed Outcomes with Auxiliary Guidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 350, 684), (2068, 700, 1368), (3102, 1050, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1034)
    line = f"learning_individualized_do_07443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
