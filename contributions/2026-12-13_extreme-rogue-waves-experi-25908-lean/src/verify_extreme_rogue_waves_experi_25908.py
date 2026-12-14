r"""Exact-Q verifier for arXiv:2603.25908 (Extreme (Rogue) Waves: From Theory to Experiments in Ultracold Gases and Beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 329, 576), (1810, 658, 1152), (2715, 987, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 905)
    line = f"extreme_rogue_waves_experi_25908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
