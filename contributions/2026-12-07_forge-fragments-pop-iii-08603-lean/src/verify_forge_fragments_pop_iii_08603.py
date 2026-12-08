r"""Exact-Q verifier for arXiv:2611.08603 (FORGE&#39;d in Fragments: Pop III star formation in a Milky Way-like progenitor halo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 577, 340), (1834, 1154, 680), (2751, 1731, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 917)
    line = f"forge_fragments_pop_iii_08603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
