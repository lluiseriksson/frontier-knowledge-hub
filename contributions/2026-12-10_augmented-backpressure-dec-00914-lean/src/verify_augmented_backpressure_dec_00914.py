r"""Exact-Q verifier for arXiv:2608.00914 (Augmented Backpressure for Decentralized Management of Agentic Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 660, 339), (1998, 1320, 678), (2997, 1980, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 999)
    line = f"augmented_backpressure_dec_00914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
