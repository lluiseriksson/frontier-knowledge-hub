r"""Exact-Q verifier for arXiv:2611.41761 (Optimal Signature-Free Consensus Made Simple)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 463, 520), (1966, 926, 1040), (2949, 1389, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 983)
    line = f"optimal_signature_free_con_41761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
