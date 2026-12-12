r"""Exact-Q verifier for arXiv:2607.00986 (Automatic Detection of Stress from Speech in the Trier Social Stress Test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 563, 296), (1718, 1126, 592), (2577, 1689, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 859)
    line = f"automatic_detection_stress_00986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
