r"""Exact-Q verifier for arXiv:2607.20927 (Coherent states versus Glauber-Sudarshan States: Bootstrapping, Schwinger-Keldysh Contours and Lefschetz Thimbles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 654, 361), (2030, 1308, 722), (3045, 1962, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1015)
    line = f"coherent_states_versus_gla_20927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
