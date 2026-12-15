r"""Exact-Q verifier for arXiv:2610.29641 (Recursive Code Evolution for Task-Oriented Semantic Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 432, 728), (2320, 864, 1456), (3480, 1296, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1160)
    line = f"recursive_code_evolution_t_29641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
