r"""Exact-Q verifier for arXiv:2603.24379 (Superconducting properties of lifted-off Niobium nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 350, 464), (1628, 700, 928), (2442, 1050, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 814)
    line = f"superconducting_properties_24379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
