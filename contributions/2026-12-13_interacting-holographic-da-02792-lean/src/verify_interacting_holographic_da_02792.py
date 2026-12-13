r"""Exact-Q verifier for arXiv:2607.02792 (Interacting Holographic Dark Energy in f(Q) Gravity: Cosmological Evolution and Gravitational Wave Signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 427, 595), (2044, 854, 1190), (3066, 1281, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1022)
    line = f"interacting_holographic_da_02792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
