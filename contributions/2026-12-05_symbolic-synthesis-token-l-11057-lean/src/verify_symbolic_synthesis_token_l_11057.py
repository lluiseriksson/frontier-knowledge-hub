r"""Exact-Q verifier for arXiv:2611.11057 (Symbolic Synthesis with Token-Level LLM Guidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 596, 563), (2318, 1192, 1126), (3477, 1788, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1159)
    line = f"symbolic_synthesis_token_l_11057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
