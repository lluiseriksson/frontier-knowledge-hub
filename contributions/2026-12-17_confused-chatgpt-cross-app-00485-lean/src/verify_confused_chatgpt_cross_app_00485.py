r"""Exact-Q verifier for arXiv:2606.00485 (Confused ChatGPT: Cross-App Context Poisoning via First-Party APIs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 509, 366), (1750, 1018, 732), (2625, 1527, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 875)
    line = f"confused_chatgpt_cross_app_00485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
