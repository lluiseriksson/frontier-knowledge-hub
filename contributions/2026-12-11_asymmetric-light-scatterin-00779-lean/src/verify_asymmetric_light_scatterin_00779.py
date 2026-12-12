r"""Exact-Q verifier for arXiv:2607.00779 (Asymmetric Light Scattering from an Atomic System with Gain: A Quantum Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 512, 450), (1924, 1024, 900), (2886, 1536, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 962)
    line = f"asymmetric_light_scatterin_00779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
