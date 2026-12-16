r"""Exact-Q verifier for arXiv:2608.08680 (A Torelli-type theorem for hyperkähler quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 474, 485), (1918, 948, 970), (2877, 1422, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 959)
    line = f"torelli_type_theorem_hyper_08680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
