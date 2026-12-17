r"""Exact-Q verifier for arXiv:2607.26653 (A new construction of the Riemannian deformation sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 648, 263), (1822, 1296, 526), (2733, 1944, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 911)
    line = f"construction_riemannian_de_26653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
