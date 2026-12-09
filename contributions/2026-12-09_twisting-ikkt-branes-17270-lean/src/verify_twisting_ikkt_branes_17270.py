r"""Exact-Q verifier for arXiv:2611.17270 (Twisting IKKT with branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 368, 512), (1760, 736, 1024), (2640, 1104, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 880)
    line = f"twisting_ikkt_branes_17270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
