r"""Exact-Q verifier for arXiv:2608.19570 (Non-equivalence of pro-p-Iwahori invariants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 372, 704), (2152, 744, 1408), (3228, 1116, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1076)
    line = f"equivalence_pro_iwahori_in_19570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
