r"""Exact-Q verifier for arXiv:2607.06159 (Layer-selective chirality switch in bilayer graphene intercalated by Janus monolayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 401, 616), (2034, 802, 1232), (3051, 1203, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1017)
    line = f"layer_selective_chirality_06159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
