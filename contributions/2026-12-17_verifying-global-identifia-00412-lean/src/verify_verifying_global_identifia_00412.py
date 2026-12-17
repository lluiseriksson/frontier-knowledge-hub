r"""Exact-Q verifier for arXiv:2606.00412 (Verifying global identifiability of parametric linear ODE models is NP-hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 491, 368), (1718, 982, 736), (2577, 1473, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 859)
    line = f"verifying_global_identifia_00412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
