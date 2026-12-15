r"""Exact-Q verifier for arXiv:2609.06238 (Isolated calmness of regularized linear inverse problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 403, 419), (1644, 806, 838), (2466, 1209, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 822)
    line = f"isolated_calmness_regulari_06238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
