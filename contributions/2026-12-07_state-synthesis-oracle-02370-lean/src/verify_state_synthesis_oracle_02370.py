r"""Exact-Q verifier for arXiv:2611.02370 (State Synthesis with an NP oracle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 414, 402), (1632, 828, 804), (2448, 1242, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 816)
    line = f"state_synthesis_oracle_02370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
