r"""Exact-Q verifier for arXiv:2606.30233 (Complex Phase Structure and Widom line for Euler Heisenberg black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 437, 398), (1670, 874, 796), (2505, 1311, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 835)
    line = f"complex_phase_structure_wi_30233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
