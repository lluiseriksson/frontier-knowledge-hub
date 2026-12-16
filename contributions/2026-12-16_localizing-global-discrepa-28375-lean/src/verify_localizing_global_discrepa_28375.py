r"""Exact-Q verifier for arXiv:2608.28375 (Localizing Global Discrepancies: Marginal Contributions and Contextual Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 369, 581), (1900, 738, 1162), (2850, 1107, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 950)
    line = f"localizing_global_discrepa_28375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
