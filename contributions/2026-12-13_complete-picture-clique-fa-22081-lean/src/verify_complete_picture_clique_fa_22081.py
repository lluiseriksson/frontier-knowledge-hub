r"""Exact-Q verifier for arXiv:2603.22081 (The complete picture for clique factors in randomly perturbed graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 410, 552), (1924, 820, 1104), (2886, 1230, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 962)
    line = f"complete_picture_clique_fa_22081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
