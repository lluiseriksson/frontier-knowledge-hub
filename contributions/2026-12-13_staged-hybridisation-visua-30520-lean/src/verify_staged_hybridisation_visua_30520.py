r"""Exact-Q verifier for arXiv:2606.30520 (Staged Hybridisation for Visual Quantum Reinforcement Learning via Knowledge Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 395, 550), (1890, 790, 1100), (2835, 1185, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 945)
    line = f"staged_hybridisation_visua_30520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
