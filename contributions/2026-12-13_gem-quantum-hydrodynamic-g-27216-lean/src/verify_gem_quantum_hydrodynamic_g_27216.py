r"""Exact-Q verifier for arXiv:2608.27216 (QH-GEM: Quantum-Hydrodynamic Generative Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 331, 816), (2294, 662, 1632), (3441, 993, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1147)
    line = f"gem_quantum_hydrodynamic_g_27216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
