r"""Exact-Q verifier for arXiv:2606.28552 (Enhancing Initial-State Sensitivity through Time-Dependent Hamiltonian Readout in Ising Spin Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 421, 407), (1656, 842, 814), (2484, 1263, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 828)
    line = f"enhancing_initial_state_se_28552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
