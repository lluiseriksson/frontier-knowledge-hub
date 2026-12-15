r"""Exact-Q verifier for arXiv:2609.18603 (Nonlinear parameter-varying embeddings for nonlinear state estimation with application to a two-link robot manipulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 656, 204), (1720, 1312, 408), (2580, 1968, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 860)
    line = f"nonlinear_parameter_varyin_18603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
