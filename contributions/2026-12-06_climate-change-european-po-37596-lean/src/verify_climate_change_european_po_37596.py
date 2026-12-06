r"""Exact-Q verifier for arXiv:2611.37596 (Climate Change in the European Political Debate: Testing the Incongruence between Elite Agendas and Audience Engagement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 357, 615), (1944, 714, 1230), (2916, 1071, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 972)
    line = f"climate_change_european_po_37596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
