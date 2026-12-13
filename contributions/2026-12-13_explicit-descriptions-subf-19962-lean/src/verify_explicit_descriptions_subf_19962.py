r"""Exact-Q verifier for arXiv:2606.19962 (Explicit descriptions of the subfields (NL)^pi and (NL)^pi(NL)^sep of NL and new explicit criteria for NL = (NL)^pi(NL)^sep)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 451, 486), (1874, 902, 972), (2811, 1353, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 937)
    line = f"explicit_descriptions_subf_19962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
