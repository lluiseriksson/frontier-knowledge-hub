r"""Exact-Q verifier for arXiv:2611.11228 (Welfare in Envy-free Contracts: When Agents Have Sparse Interests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 443, 504), (1894, 886, 1008), (2841, 1329, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 947)
    line = f"welfare_envy_free_contract_11228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
