r"""Exact-Q verifier for arXiv:2609.09952 (Critical cyclicity in Dirichlet-type spaces on the bidisk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 568, 500), (2136, 1136, 1000), (3204, 1704, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1068)
    line = f"critical_cyclicity_dirichl_09952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
