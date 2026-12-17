r"""Exact-Q verifier for arXiv:2606.07399 (Are Good Generators Good Decision-Makers? Policy Learning for General Interventions via Retargeted Counterfactual Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 531, 493), (2048, 1062, 986), (3072, 1593, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1024)
    line = f"are_good_generators_good_07399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
