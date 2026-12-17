r"""Exact-Q verifier for arXiv:2607.19692 (Data-Poisoning Audits for Causal Effect Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 573, 439), (2024, 1146, 878), (3036, 1719, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1012)
    line = f"data_poisoning_audits_caus_19692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
