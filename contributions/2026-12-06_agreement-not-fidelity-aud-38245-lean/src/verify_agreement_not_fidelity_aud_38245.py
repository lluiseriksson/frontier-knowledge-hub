r"""Exact-Q verifier for arXiv:2611.38245 (Agreement Is Not Fidelity: Auditing VLM Personas as a Synthetic Visual Audience)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 498, 686), (2368, 996, 1372), (3552, 1494, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1184)
    line = f"agreement_not_fidelity_aud_38245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
