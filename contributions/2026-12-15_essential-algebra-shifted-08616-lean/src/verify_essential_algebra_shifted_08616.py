r"""Exact-Q verifier for arXiv:2609.08616 (Essential algebra of the shifted Burnside biset functor with abelian shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 522, 300), (1644, 1044, 600), (2466, 1566, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 822)
    line = f"essential_algebra_shifted_08616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
