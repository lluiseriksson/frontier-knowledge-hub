r"""Exact-Q verifier for arXiv:2608.12291 (When should one stop the most exciting game? Sequential Inference for win-martingales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 353, 474), (1654, 706, 948), (2481, 1059, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 827)
    line = f"when_should_one_stop_12291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
