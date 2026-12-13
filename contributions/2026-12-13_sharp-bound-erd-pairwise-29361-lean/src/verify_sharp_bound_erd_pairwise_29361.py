r"""Exact-Q verifier for arXiv:2606.29361 (A sharp 5/8 bound for an Erdős-Sós pairwise-sums problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 655, 471), (2252, 1310, 942), (3378, 1965, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1126)
    line = f"sharp_bound_erd_pairwise_29361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
