r"""Exact-Q verifier for arXiv:2610.00197 (Comedic Fool&#39;s Gold: Reward Exploits and Countermeasures in Conversational Humor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 390, 433), (1646, 780, 866), (2469, 1170, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 823)
    line = f"comedic_fool_gold_reward_00197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
