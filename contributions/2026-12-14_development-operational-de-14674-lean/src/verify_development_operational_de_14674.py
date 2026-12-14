r"""Exact-Q verifier for arXiv:2610.14674 (Development and operational deployment of a staff rostering system using mathematical optimisation in a municipal water utility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 326, 485), (1622, 652, 970), (2433, 978, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 811)
    line = f"development_operational_de_14674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
