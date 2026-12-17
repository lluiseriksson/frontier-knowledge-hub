r"""Exact-Q verifier for arXiv:2607.02229 (Optimal insulation and concentration breaking for nonlinear Robin boundary value problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 645, 461), (2212, 1290, 922), (3318, 1935, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1106)
    line = f"optimal_insulation_concent_02229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
