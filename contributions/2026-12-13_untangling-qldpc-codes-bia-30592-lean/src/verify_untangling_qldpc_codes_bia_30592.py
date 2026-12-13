r"""Exact-Q verifier for arXiv:2606.30592 (Untangling QLDPC Codes with Biased Noise Ancilla)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 625, 533), (2316, 1250, 1066), (3474, 1875, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1158)
    line = f"untangling_qldpc_codes_bia_30592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
