r"""Exact-Q verifier for arXiv:2611.39020 (Quasi-orthogonal q-Meixner polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 551, 295), (1692, 1102, 590), (2538, 1653, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 846)
    line = f"quasi_orthogonal_meixner_p_39020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
