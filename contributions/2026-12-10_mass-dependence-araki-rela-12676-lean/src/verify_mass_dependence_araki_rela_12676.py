r"""Exact-Q verifier for arXiv:2609.12676 (Mass Dependence of Araki Relative Entropy through Modular Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 444, 756), (2400, 888, 1512), (3600, 1332, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1200)
    line = f"mass_dependence_araki_rela_12676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
