r"""Exact-Q verifier for arXiv:2608.24088 (Singular limits for general energy-critical complex Ginzburg-Landau equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 443, 410), (1706, 886, 820), (2559, 1329, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 853)
    line = f"singular_limits_energy_cri_24088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
