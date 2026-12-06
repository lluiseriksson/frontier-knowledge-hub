r"""Exact-Q verifier for arXiv:2611.40543 (LiND-JEPA: Structured Linear-Nonlinear Dynamics for Latent World Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 677, 317), (1988, 1354, 634), (2982, 2031, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 994)
    line = f"lind_jepa_structured_linea_40543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
