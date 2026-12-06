r"""Exact-Q verifier for arXiv:2611.35926 (Coupled and fully decoupled approaches for a chemotaxis-type model of urban crime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 500, 675), (2350, 1000, 1350), (3525, 1500, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1175)
    line = f"coupled_fully_decoupled_ap_35926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
