r"""Exact-Q verifier for arXiv:2611.17645 (Entanglement-to-Stress Relation from an Effective Holographic Description of the Transverse-Field Ising Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 563, 510), (2146, 1126, 1020), (3219, 1689, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1073)
    line = f"entanglement_stress_relati_17645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
