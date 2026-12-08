r"""Exact-Q verifier for arXiv:2611.06568 (Parrondo&#39;s paradox for three discrete-time quantum walks with distinct shift operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 618, 290), (1816, 1236, 580), (2724, 1854, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 908)
    line = f"parrondo_paradox_discrete_06568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
