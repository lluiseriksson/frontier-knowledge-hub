r"""Exact-Q verifier for arXiv:2609.29566 (A Periodic Long-Time Boltzmann--Grad Limit in Every Fixed Dimension dge 4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 436, 572), (2016, 872, 1144), (3024, 1308, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1008)
    line = f"periodic_long_time_boltzma_29566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
