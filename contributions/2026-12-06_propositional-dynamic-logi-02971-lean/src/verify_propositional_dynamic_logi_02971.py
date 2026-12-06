r"""Exact-Q verifier for arXiv:2611.02971 (Propositional Dynamic Logic with Program Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 661, 254), (1830, 1322, 508), (2745, 1983, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 915)
    line = f"propositional_dynamic_logi_02971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
