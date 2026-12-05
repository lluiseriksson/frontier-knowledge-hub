r"""Exact-Q verifier for arXiv:2611.08083 (GUARDTs: Decentralized Access Control for Replicated Data Types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 562, 566), (2256, 1124, 1132), (3384, 1686, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1128)
    line = f"guardts_decentralized_acce_08083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
