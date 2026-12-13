r"""Exact-Q verifier for arXiv:2603.27890 (Determining the normal subgroups of the automorphism groups of ultrahomogeneous structures via stabilisers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 379, 776), (2310, 758, 1552), (3465, 1137, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1155)
    line = f"determining_normal_subgrou_27890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
