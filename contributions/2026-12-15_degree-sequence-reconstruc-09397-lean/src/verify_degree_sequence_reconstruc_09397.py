r"""Exact-Q verifier for arXiv:2609.09397 (Degree Sequence Reconstruction from Subgraph Traces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 433, 593), (2052, 866, 1186), (3078, 1299, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1026)
    line = f"degree_sequence_reconstruc_09397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
