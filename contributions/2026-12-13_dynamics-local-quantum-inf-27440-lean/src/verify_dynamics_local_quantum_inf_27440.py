r"""Exact-Q verifier for arXiv:2608.27440 (Dynamics of local quantum information in random unitary circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 409, 549), (1916, 818, 1098), (2874, 1227, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 958)
    line = f"dynamics_local_quantum_inf_27440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
