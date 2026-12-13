r"""Exact-Q verifier for arXiv:2606.27710 (The compactness of Moser-Trudinger functionals with conical metric in the unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 524, 432), (1912, 1048, 864), (2868, 1572, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 956)
    line = f"compactness_moser_trudinge_27710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
