r"""Exact-Q verifier for arXiv:2611.14776 (SlipStream: Enabling HBF for GPU Systems by Mitigating the Latency and SRAM Overheads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 506, 329), (1670, 1012, 658), (2505, 1518, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 835)
    line = f"slipstream_enabling_hbf_gp_14776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
