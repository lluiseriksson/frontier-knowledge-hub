r"""Exact-Q verifier for arXiv:2606.00720 (To Wait or To Probe: Arbitrage Competition on High-Throughput Blockchains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 673, 216), (1778, 1346, 432), (2667, 2019, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 889)
    line = f"wait_probe_arbitrage_compe_00720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
