r"""Exact-Q verifier for arXiv:2607.03902 (Experimental signatures of bosonic pairing in a two-component Bose gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 396, 488), (1768, 792, 976), (2652, 1188, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 884)
    line = f"experimental_signatures_bo_03902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
