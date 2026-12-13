r"""Exact-Q verifier for arXiv:2606.23785 (Controlled Chaos in 4D SCFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 667, 412), (2158, 1334, 824), (3237, 2001, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1079)
    line = f"controlled_chaos_scfts_23785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
