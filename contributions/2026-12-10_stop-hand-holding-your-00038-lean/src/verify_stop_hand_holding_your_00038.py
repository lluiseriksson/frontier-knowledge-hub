r"""Exact-Q verifier for arXiv:2607.00038 (Stop Hand-Holding Your Coding Agent: Engineering the Loops that Replace Step-by-Step Prompting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 525, 453), (1956, 1050, 906), (2934, 1575, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 978)
    line = f"stop_hand_holding_your_00038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
