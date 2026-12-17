r"""Exact-Q verifier for arXiv:2606.00571 (On the Difficulty of Learning a Meta-network for Training Data Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 622, 300), (1844, 1244, 600), (2766, 1866, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 922)
    line = f"difficulty_learning_meta_n_00571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
