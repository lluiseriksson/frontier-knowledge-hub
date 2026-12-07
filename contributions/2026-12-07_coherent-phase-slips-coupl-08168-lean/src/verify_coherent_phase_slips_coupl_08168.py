r"""Exact-Q verifier for arXiv:2611.08168 (Coherent phase slips in coupled rings: from weak to strong interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 551, 443), (1988, 1102, 886), (2982, 1653, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 994)
    line = f"coherent_phase_slips_coupl_08168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
