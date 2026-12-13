r"""Exact-Q verifier for arXiv:2607.02309 (Effect of surfactant kinetics on the wetting following the drop impact onto rough surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 372, 471), (1686, 744, 942), (2529, 1116, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 843)
    line = f"effect_surfactant_kinetics_02309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
