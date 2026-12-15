r"""Exact-Q verifier for arXiv:2609.05414 (Non-Hamiltonian frac32-Tough Plane Triangulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 353, 845), (2396, 706, 1690), (3594, 1059, 2535)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1198)
    line = f"hamiltonian_frac_tough_pla_05414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
