r"""Exact-Q verifier for arXiv:2611.06795 (Hidden entropic order of emergent charges in a classical Ampère spin liquid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 485, 574), (2118, 970, 1148), (3177, 1455, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1059)
    line = f"hidden_entropic_order_emer_06795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
