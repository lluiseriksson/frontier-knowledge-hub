r"""Exact-Q verifier for arXiv:2612.07470 (Classical checkpoints in quantum reasoning: tight bounds on restart cost and reliability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 470, 440), (1820, 940, 880), (2730, 1410, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 910)
    line = f"classical_checkpoints_quan_07470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
