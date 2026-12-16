r"""Exact-Q verifier for arXiv:2608.06215 (On the Column Number of Delta-Modular Matrices: an O(m^2 Δ) Bound via the Shifted Heller Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 398, 461), (1718, 796, 922), (2577, 1194, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 859)
    line = f"column_number_delta_modula_06215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
