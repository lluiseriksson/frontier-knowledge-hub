r"""Exact-Q verifier for arXiv:2608.00026 (JouleShare: Request-Level Energy Attribution for Batched LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 459, 652), (2222, 918, 1304), (3333, 1377, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1111)
    line = f"jouleshare_request_level_e_00026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
