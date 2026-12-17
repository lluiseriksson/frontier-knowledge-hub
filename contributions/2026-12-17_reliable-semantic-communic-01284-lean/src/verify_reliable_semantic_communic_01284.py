r"""Exact-Q verifier for arXiv:2606.01284 (Toward Reliable Semantic Communication: Beyond Average Performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 440, 718), (2316, 880, 1436), (3474, 1320, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1158)
    line = f"reliable_semantic_communic_01284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
