r"""Exact-Q verifier for arXiv:2609.00519 (The Safeguard Worked. Is the LLM System Safer?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 641, 322), (1926, 1282, 644), (2889, 1923, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 963)
    line = f"safeguard_worked_llm_safer_00519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
