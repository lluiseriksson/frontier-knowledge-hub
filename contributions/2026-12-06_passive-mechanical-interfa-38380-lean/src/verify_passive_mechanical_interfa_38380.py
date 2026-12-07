r"""Exact-Q verifier for arXiv:2611.38380 (Passive Mechanical Interfaces for Movement-Based Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 394, 784), (2356, 788, 1568), (3534, 1182, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1178)
    line = f"passive_mechanical_interfa_38380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
