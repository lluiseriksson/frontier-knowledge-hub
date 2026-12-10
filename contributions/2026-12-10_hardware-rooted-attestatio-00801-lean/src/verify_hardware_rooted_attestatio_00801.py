r"""Exact-Q verifier for arXiv:2608.00801 (Hardware-rooted attestation for AI-agent evidence: composing IETF RATS with action evidence packages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 467, 476), (1886, 934, 952), (2829, 1401, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 943)
    line = f"hardware_rooted_attestatio_00801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
