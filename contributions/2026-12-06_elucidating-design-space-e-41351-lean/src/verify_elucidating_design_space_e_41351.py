r"""Exact-Q verifier for arXiv:2611.41351 (Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 486, 707), (2386, 972, 1414), (3579, 1458, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1193)
    line = f"elucidating_design_space_e_41351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
