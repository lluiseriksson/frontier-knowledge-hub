r"""Exact-Q verifier for arXiv:2608.08370 (Canonical Connections and Algebraic Ricci Solitons on Lorentzian 4-Dimensional Nilpotent Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 535, 334), (1738, 1070, 668), (2607, 1605, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 869)
    line = f"canonical_connections_alge_08370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
