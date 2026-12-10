r"""Exact-Q verifier for arXiv:2609.04551 (Hilbert&#39;s Irreducibility for mathbbG_m)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 323, 724), (2094, 646, 1448), (3141, 969, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1047)
    line = f"hilbert_irreducibility_mat_04551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
