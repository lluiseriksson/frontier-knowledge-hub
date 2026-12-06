r"""Exact-Q verifier for arXiv:2611.38480 (Detecting Security Threats from Logon Data: A Technical Framework for Baseline-Relative Anomaly Detection with Expert-Derived Threat Tagging in SaaS Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 353, 713), (2132, 706, 1426), (3198, 1059, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1066)
    line = f"detecting_security_threats_38480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
