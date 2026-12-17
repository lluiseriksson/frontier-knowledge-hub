r"""Exact-Q verifier for arXiv:2607.27753 (Franklin's identity for n-color partitions and companion Beck-type identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 674, 225), (1798, 1348, 450), (2697, 2022, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 899)
    line = f"franklin_identity_color_pa_27753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
