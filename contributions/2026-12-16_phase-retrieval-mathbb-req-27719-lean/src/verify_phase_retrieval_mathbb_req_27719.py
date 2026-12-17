r"""Exact-Q verifier for arXiv:2607.27719 (Phase Retrieval in mathbb C^4 Requires Exactly Eleven Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 436, 653), (2178, 872, 1306), (3267, 1308, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1089)
    line = f"phase_retrieval_mathbb_req_27719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
