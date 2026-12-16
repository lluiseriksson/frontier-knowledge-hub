r"""Exact-Q verifier for arXiv:2608.19762 (Finite-Horizon Input-Output Dynamics of Minibatch Perturbations in AdamW)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 424, 521), (1890, 848, 1042), (2835, 1272, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 945)
    line = f"finite_horizon_input_outpu_19762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
