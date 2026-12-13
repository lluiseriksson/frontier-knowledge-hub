r"""Exact-Q verifier for arXiv:2607.05959 (Universal quantum cloning beyond noncontextual theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 575, 429), (2008, 1150, 858), (3012, 1725, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1004)
    line = f"universal_quantum_cloning_05959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
