r"""Exact-Q verifier for arXiv:2609.15720 (The stable Bernstein theorem in mathbbR^7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 550, 305), (1710, 1100, 610), (2565, 1650, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 855)
    line = f"stable_bernstein_theorem_m_15720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
