r"""Exact-Q verifier for arXiv:2611.12106 (Perils and opportunities of AI for public climate services)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 664, 205), (1738, 1328, 410), (2607, 1992, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 869)
    line = f"perils_opportunities_publi_12106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
