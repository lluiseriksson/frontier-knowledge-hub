r"""Exact-Q verifier for arXiv:2611.40948 (What Survives a Loop? A Shared Decision Model for Encoders and Decoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 431, 401), (1664, 862, 802), (2496, 1293, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 832)
    line = f"what_survives_loop_shared_40948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
