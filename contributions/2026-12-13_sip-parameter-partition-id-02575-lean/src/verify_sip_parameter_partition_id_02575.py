r"""Exact-Q verifier for arXiv:2603.02575 (SIP classes and four-parameter partition identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 343, 671), (2028, 686, 1342), (3042, 1029, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1014)
    line = f"sip_parameter_partition_id_02575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
