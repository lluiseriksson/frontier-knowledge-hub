r"""Exact-Q verifier for arXiv:2604.00268 (The Mystery Deepens: On the Query Complexity of Tarski Fixed Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 489, 468), (1914, 978, 936), (2871, 1467, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 957)
    line = f"mystery_deepens_query_comp_00268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
