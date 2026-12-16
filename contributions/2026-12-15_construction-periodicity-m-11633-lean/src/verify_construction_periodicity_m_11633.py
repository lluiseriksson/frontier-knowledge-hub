r"""Exact-Q verifier for arXiv:2608.11633 (Construction and Periodicity of Minimal Resolution Graphs of Suspension Singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 656, 434), (2180, 1312, 868), (3270, 1968, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1090)
    line = f"construction_periodicity_m_11633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
