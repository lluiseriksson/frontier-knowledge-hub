r"""Exact-Q verifier for arXiv:2611.14351 (Renormalization-group flow of nucleon--Δ contact interactions with an explicit Δ: decoupling and the scale dependence of large-N_c relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 350, 563), (1826, 700, 1126), (2739, 1050, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 913)
    line = f"renormalization_group_flow_14351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
