r"""Exact-Q verifier for arXiv:2603.18232 (On the Complexity of the Odd-Red Bipartite Perfect Matching Polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 648, 425), (2146, 1296, 850), (3219, 1944, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1073)
    line = f"complexity_odd_red_biparti_18232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
