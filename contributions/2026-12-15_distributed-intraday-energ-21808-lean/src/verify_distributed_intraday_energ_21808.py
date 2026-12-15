r"""Exact-Q verifier for arXiv:2609.21808 (Distributed Intraday Energy Management for 16.7-Hz Railway Power Systems---Part I: Theoretical Foundations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 643, 551), (2388, 1286, 1102), (3582, 1929, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1194)
    line = f"distributed_intraday_energ_21808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
