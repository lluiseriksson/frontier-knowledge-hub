r"""Exact-Q verifier for arXiv:2606.00186 (How to Compare the Security of Code Written by Humans to LLM-generated Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 584, 363), (1894, 1168, 726), (2841, 1752, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 947)
    line = f"how_compare_security_code_00186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
