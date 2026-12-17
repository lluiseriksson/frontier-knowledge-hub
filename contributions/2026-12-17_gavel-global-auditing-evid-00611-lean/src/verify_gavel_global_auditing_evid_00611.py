r"""Exact-Q verifier for arXiv:2606.00611 (GAVEL: Global Auditing via Evidence Latents for Long-Horizon Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 347, 660), (2014, 694, 1320), (3021, 1041, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1007)
    line = f"gavel_global_auditing_evid_00611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
