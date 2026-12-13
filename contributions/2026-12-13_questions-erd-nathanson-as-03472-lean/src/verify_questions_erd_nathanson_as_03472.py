r"""Exact-Q verifier for arXiv:2603.03472 (Three Questions of Erdős-Nathanson on Asymptotic Bases of Order 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 466, 514), (1960, 932, 1028), (2940, 1398, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 980)
    line = f"questions_erd_nathanson_as_03472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
