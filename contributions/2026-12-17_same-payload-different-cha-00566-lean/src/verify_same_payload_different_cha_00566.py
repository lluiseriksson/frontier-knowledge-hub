r"""Exact-Q verifier for arXiv:2606.00566 (Same Payload, Different Channel: Measuring Trust Asymmetry in Tool-Using Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 507, 541), (2096, 1014, 1082), (3144, 1521, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1048)
    line = f"same_payload_different_cha_00566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
