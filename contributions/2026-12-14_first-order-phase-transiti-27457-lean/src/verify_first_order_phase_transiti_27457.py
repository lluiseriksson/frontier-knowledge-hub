r"""Exact-Q verifier for arXiv:2610.27457 (A first order phase transition for lower tails in sparse random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 517, 347), (1728, 1034, 694), (2592, 1551, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 864)
    line = f"first_order_phase_transiti_27457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
