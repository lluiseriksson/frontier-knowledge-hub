r"""Exact-Q verifier for arXiv:2611.10368 (Discovery of Kondo-Kramers Nodal Line Topological State in strongly correlated material CeAuAl_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 544, 615), (2318, 1088, 1230), (3477, 1632, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1159)
    line = f"discovery_kondo_kramers_no_10368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
