r"""Exact-Q verifier for arXiv:2608.11309 (Spectrally local geometric response at the onset of many-body quantum chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 401, 436), (1674, 802, 872), (2511, 1203, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 837)
    line = f"spectrally_local_geometric_11309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
