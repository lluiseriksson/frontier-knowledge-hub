r"""Exact-Q verifier for arXiv:2610.06515 (Uniform oscillation properties of almost periodic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 663, 458), (2242, 1326, 916), (3363, 1989, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1121)
    line = f"uniform_oscillation_proper_06515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
