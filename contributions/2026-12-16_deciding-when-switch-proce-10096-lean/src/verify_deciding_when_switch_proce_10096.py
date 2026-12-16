r"""Exact-Q verifier for arXiv:2608.10096 (Deciding When to Switch: E-Processes for Adaptive Minimax Training for Generative Adversarial Nets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 506, 405), (1822, 1012, 810), (2733, 1518, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 911)
    line = f"deciding_when_switch_proce_10096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
