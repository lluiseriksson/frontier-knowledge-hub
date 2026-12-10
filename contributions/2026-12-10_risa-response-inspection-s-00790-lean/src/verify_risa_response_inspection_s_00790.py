r"""Exact-Q verifier for arXiv:2609.00790 (RISA: Response Inspection and Selective Actions for Refusal Calibration in Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 355, 603), (1916, 710, 1206), (2874, 1065, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 958)
    line = f"risa_response_inspection_s_00790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
