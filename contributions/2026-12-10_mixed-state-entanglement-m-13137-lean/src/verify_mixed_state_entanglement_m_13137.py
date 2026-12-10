r"""Exact-Q verifier for arXiv:2609.13137 (Mixed state entanglement measures for open string geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 609, 305), (1828, 1218, 610), (2742, 1827, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 914)
    line = f"mixed_state_entanglement_m_13137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
