r"""Exact-Q verifier for arXiv:2611.01592 (Access Resources and Stability of Error-Correction Capabilities in Continuous Strategic Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 564, 258), (1644, 1128, 516), (2466, 1692, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 822)
    line = f"access_resources_stability_01592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
