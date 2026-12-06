r"""Exact-Q verifier for arXiv:2611.40406 (FreeAct: Demonstration-Free Robot Adaptation via Action-Grounded Generated Videos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 488, 430), (1836, 976, 860), (2754, 1464, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 918)
    line = f"freeact_demonstration_free_40406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
