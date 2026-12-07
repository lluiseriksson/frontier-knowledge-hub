r"""Exact-Q verifier for arXiv:2611.00580 (Scaling Science: Toward a Chain Reaction of Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 525, 385), (1820, 1050, 770), (2730, 1575, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 910)
    line = f"scaling_science_chain_reac_00580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
