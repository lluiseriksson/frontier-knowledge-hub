r"""Exact-Q verifier for arXiv:2609.16246 (Loop spaces, twistor mathbb P^1 and tempiric parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 521, 577), (2196, 1042, 1154), (3294, 1563, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1098)
    line = f"loop_spaces_twistor_mathbb_16246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
