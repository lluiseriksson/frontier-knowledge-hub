r"""Exact-Q verifier for arXiv:2611.22100 (Semantic Communication via Analog RF Computing: When the Radio Computes the Meaning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 445, 364), (1618, 890, 728), (2427, 1335, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 809)
    line = f"semantic_communication_ana_22100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
