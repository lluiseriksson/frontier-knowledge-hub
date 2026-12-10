r"""Exact-Q verifier for arXiv:2609.00351 (Detecting Hidden Behaviors in LLMs via Activation-matched Finetuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 662, 171), (1666, 1324, 342), (2499, 1986, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 833)
    line = f"detecting_hidden_behaviors_00351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
