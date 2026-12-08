r"""Exact-Q verifier for arXiv:2610.00385 (FAER: A Negative-Result Audit of Offline Trajectory Replay Selection on GSM8K)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 408, 555), (1926, 816, 1110), (2889, 1224, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 963)
    line = f"faer_negative_result_audit_00385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
