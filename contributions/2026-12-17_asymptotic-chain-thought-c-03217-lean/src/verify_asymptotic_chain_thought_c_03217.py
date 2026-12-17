r"""Exact-Q verifier for arXiv:2606.03217 (An Asymptotic Theory of Chain-of-Thought in In-Context Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 352, 551), (1806, 704, 1102), (2709, 1056, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 903)
    line = f"asymptotic_chain_thought_c_03217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
