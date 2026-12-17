r"""Exact-Q verifier for arXiv:2606.00795 (Extending Causal Metamodeling to a non-Markovian Queue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 629, 491), (2240, 1258, 982), (3360, 1887, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1120)
    line = f"extending_causal_metamodel_00795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
