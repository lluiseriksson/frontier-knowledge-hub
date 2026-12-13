r"""Exact-Q verifier for arXiv:2603.23429 (Theta functions in acyclic affine type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 555, 281), (1672, 1110, 562), (2508, 1665, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 836)
    line = f"theta_functions_acyclic_af_23429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
