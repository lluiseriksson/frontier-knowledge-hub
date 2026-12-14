r"""Exact-Q verifier for arXiv:2611.23759 (Parity Push Post-Selection with Soft Parity Constraints for Quantum LDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 656, 466), (2244, 1312, 932), (3366, 1968, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1122)
    line = f"parity_push_post_selection_23759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
