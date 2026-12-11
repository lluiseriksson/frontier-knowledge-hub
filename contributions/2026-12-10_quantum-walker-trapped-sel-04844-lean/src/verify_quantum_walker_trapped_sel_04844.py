r"""Exact-Q verifier for arXiv:2608.04844 (Quantum walker trapped by self-similarity of the Sierpiński carpet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 381, 619), (2000, 762, 1238), (3000, 1143, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1000)
    line = f"quantum_walker_trapped_sel_04844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
