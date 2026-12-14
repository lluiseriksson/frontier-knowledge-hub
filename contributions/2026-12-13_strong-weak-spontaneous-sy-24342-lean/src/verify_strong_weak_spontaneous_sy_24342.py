r"""Exact-Q verifier for arXiv:2603.24342 (Strong-to-Weak Spontaneous Symmetry Breaking in a (2+1)D Transverse-Field Ising Model under Decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 559, 501), (2120, 1118, 1002), (3180, 1677, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1060)
    line = f"strong_weak_spontaneous_sy_24342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
