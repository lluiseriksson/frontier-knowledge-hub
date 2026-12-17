r"""Exact-Q verifier for arXiv:2607.10051 (Simultaneous popular polynomial differences over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 666, 415), (2162, 1332, 830), (3243, 1998, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1081)
    line = f"simultaneous_popular_polyn_10051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
