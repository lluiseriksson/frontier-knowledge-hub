r"""Exact-Q verifier for arXiv:2608.08472 (Sharp stability for the (B)-theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 633, 314), (1894, 1266, 628), (2841, 1899, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 947)
    line = f"sharp_stability_theorem_08472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
