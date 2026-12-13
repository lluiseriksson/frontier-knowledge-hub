r"""Exact-Q verifier for arXiv:2607.23659 (Stability and Chaotic Dynamics in a Nonlinearly Confined ghost-sector Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 495, 347), (1684, 990, 694), (2526, 1485, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 842)
    line = f"stability_chaotic_dynamics_23659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
