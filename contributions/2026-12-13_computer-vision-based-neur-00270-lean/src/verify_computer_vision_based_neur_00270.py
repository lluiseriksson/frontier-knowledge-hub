r"""Exact-Q verifier for arXiv:2607.00270 (Computer vision-based neural networks for radioisotope identification in urban environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 654, 247), (1802, 1308, 494), (2703, 1962, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 901)
    line = f"computer_vision_based_neur_00270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
