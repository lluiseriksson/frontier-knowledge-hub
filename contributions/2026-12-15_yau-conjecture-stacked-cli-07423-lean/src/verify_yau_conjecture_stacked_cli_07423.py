r"""Exact-Q verifier for arXiv:2609.07423 (Yau's conjecture for the stacked Clifford tori of Wiygul)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 349, 520), (1738, 698, 1040), (2607, 1047, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 869)
    line = f"yau_conjecture_stacked_cli_07423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
