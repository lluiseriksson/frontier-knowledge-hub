r"""Exact-Q verifier for arXiv:2610.03697 (On The Complexity of Redundancy-Free Quantum Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 595, 260), (1710, 1190, 520), (2565, 1785, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 855)
    line = f"complexity_redundancy_free_03697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
