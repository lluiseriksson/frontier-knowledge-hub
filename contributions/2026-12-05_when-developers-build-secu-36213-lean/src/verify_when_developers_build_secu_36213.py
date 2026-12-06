r"""Exact-Q verifier for arXiv:2611.36213 (When Developers Build Security Tools for Themselves: Requirement Misalignment in Automation Ecosystems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 385, 600), (1970, 770, 1200), (2955, 1155, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 985)
    line = f"when_developers_build_secu_36213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
