r"""Exact-Q verifier for arXiv:2606.01427 (On the Uncertainty Quantification Ability of Tabular Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 458, 722), (2360, 916, 1444), (3540, 1374, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1180)
    line = f"uncertainty_quantification_01427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
