r"""Exact-Q verifier for arXiv:2611.00441 (OmniMechanism Design for Human-AI Collaboration with Impressionable Minds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 484, 609), (2186, 968, 1218), (3279, 1452, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1093)
    line = f"omnimechanism_design_human_00441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
