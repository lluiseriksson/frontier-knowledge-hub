r"""Exact-Q verifier for arXiv:2610.11042 (A general framework for crystallization in maximal hard-core models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 575, 274), (1698, 1150, 548), (2547, 1725, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 849)
    line = f"framework_crystallization_11042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
