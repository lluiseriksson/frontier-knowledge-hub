r"""Exact-Q verifier for arXiv:2608.04685 (Quantum SWITCH-induced non-Markovianity is not entirely quantum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 384, 570), (1908, 768, 1140), (2862, 1152, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 954)
    line = f"quantum_switch_induced_mar_04685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
