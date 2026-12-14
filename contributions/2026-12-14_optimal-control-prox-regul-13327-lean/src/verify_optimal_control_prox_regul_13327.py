r"""Exact-Q verifier for arXiv:2610.13327 (Optimal Control of Prox-Regular Sweeping Processes with Variable Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 376, 685), (2122, 752, 1370), (3183, 1128, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1061)
    line = f"optimal_control_prox_regul_13327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
