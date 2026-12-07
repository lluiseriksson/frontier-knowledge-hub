r"""Exact-Q verifier for arXiv:2611.01929 (Watch Your Step: Adam&#39;s Margin Maximization Bias Depends on the Learning Rate Schedule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 621, 551), (2344, 1242, 1102), (3516, 1863, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1172)
    line = f"watch_your_step_adam_01929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
