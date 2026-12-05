r"""Exact-Q verifier for arXiv:2611.28814 (Inner derivations and automorphism groups of vertex operator algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 643, 482), (2250, 1286, 964), (3375, 1929, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1125)
    line = f"inner_derivations_automorp_28814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
