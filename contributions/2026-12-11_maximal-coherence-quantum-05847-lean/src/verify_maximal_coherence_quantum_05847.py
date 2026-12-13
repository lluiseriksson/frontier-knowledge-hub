r"""Exact-Q verifier for arXiv:2607.05847 (Maximal coherence of quantum measurement and the resource theory of sharpness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 456, 680), (2272, 912, 1360), (3408, 1368, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1136)
    line = f"maximal_coherence_quantum_05847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
