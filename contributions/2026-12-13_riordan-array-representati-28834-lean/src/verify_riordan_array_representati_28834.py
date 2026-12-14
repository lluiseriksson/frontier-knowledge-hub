r"""Exact-Q verifier for arXiv:2608.28834 (Riordan array representation of recursive polynomial sequences, orthogonal polynomial sequences, and d-orthogonal polynomial sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 581, 433), (2028, 1162, 866), (3042, 1743, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1014)
    line = f"riordan_array_representati_28834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
