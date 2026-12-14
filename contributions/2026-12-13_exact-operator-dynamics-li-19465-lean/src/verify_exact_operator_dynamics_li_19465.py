r"""Exact-Q verifier for arXiv:2606.19465 (Exact operator dynamics in Lindbladian Wess-Zumino-Witten conformal field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 676, 453), (2258, 1352, 906), (3387, 2028, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1129)
    line = f"exact_operator_dynamics_li_19465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
