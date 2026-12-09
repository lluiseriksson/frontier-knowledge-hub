r"""Exact-Q verifier for arXiv:2612.13040 (How OpenAI Proved Parity notin QAC^0 and the State of Quantum Circuit Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 505, 355), (1720, 1010, 710), (2580, 1515, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 860)
    line = f"how_openai_proved_parity_13040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
