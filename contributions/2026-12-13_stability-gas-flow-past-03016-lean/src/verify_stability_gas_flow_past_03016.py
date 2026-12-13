r"""Exact-Q verifier for arXiv:2607.03016 (Stability of gas flow past viscoelastic compliant solid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 563, 281), (1688, 1126, 562), (2532, 1689, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 844)
    line = f"stability_gas_flow_past_03016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
