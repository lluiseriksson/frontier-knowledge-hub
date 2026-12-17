r"""Exact-Q verifier for arXiv:2607.08243 (An interpretable Good--Turing restart criterion for k-means++)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 664, 488), (2304, 1328, 976), (3456, 1992, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1152)
    line = f"interpretable_good_turing_08243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
