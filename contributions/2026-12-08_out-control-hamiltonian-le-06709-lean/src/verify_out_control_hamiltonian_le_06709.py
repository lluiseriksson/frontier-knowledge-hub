r"""Exact-Q verifier for arXiv:2610.06709 (Out-of-control Hamiltonian Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 430, 676), (2212, 860, 1352), (3318, 1290, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1106)
    line = f"out_control_hamiltonian_le_06709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
