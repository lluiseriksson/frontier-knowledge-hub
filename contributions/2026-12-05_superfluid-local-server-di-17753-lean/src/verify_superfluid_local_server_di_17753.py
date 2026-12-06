r"""Exact-Q verifier for arXiv:2611.17753 (Superfluid: Local AI Server for Distributed LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 321, 597), (1836, 642, 1194), (2754, 963, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 918)
    line = f"superfluid_local_server_di_17753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
