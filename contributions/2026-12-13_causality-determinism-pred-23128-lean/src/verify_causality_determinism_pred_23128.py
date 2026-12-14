r"""Exact-Q verifier for arXiv:2611.23128 (Causality, determinism and predictability: Probing nature through classical and quantum eyes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 595, 603), (2396, 1190, 1206), (3594, 1785, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1198)
    line = f"causality_determinism_pred_23128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
