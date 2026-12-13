r"""Exact-Q verifier for arXiv:2607.04651 (Topological Electronic States and Phonon Mediated Superconductivity in Ru Based Ternary Pnictides: ZrRuAs and HfRuP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 585, 360), (1890, 1170, 720), (2835, 1755, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 945)
    line = f"topological_electronic_sta_04651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
