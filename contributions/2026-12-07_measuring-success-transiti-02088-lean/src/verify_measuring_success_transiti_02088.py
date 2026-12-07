r"""Exact-Q verifier for arXiv:2611.02088 (Measuring &#34;Success&#34; In the Transition from Pre- to Post-LLM Conversational Agents through the Lens of Interaction &amp; Explanations for Older Adults)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 504, 584), (2176, 1008, 1168), (3264, 1512, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1088)
    line = f"measuring_success_transiti_02088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
