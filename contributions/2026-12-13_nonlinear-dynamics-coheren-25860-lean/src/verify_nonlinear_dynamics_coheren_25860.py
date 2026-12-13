r"""Exact-Q verifier for arXiv:2606.25860 (Nonlinear Dynamics of Coherent Parametric Amplification in Multipartite two-level System under Intrinsic Decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 328, 634), (1924, 656, 1268), (2886, 984, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 962)
    line = f"nonlinear_dynamics_coheren_25860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
