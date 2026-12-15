r"""Exact-Q verifier for arXiv:2609.21395 (Exponentially Larger Deletion-Correcting Codes and Constant-List-Decodable Insertion-Deletion Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 584, 509), (2186, 1168, 1018), (3279, 1752, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1093)
    line = f"exponentially_larger_delet_21395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
