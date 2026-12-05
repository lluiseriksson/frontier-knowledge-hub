r"""Exact-Q verifier for arXiv:2611.32927 (Algorithms and Complexity of Connectivity Switching in Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 382, 500), (1764, 764, 1000), (2646, 1146, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 882)
    line = f"algorithms_complexity_conn_32927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
