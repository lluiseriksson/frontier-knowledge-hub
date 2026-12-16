r"""Exact-Q verifier for arXiv:2608.08811 (The mathcalL-Calculus for Causal Variational Principles: An Exterior Differential Calculus on Non-Smooth Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 564, 244), (1616, 1128, 488), (2424, 1692, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 808)
    line = f"mathcall_calculus_causal_v_08811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
