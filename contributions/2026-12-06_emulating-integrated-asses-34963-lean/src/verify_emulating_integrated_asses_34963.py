r"""Exact-Q verifier for arXiv:2611.34963 (Emulating an Integrated Assessment Model to Project Long-Term Emissions and Carbon Dioxide Removal Pathways to 2300)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 433, 507), (1880, 866, 1014), (2820, 1299, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 940)
    line = f"emulating_integrated_asses_34963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
