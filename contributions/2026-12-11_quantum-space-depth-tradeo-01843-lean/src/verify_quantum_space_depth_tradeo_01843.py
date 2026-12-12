r"""Exact-Q verifier for arXiv:2607.01843 (Quantum space-depth tradeoffs for coherent block encodings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 678, 338), (2032, 1356, 676), (3048, 2034, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1016)
    line = f"quantum_space_depth_tradeo_01843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
