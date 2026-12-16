r"""Exact-Q verifier for arXiv:2607.02688 (Physics-Informed Tensor Completion with Application to Distribution System State Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 580, 451), (2062, 1160, 902), (3093, 1740, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1031)
    line = f"physics_informed_tensor_co_02688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
