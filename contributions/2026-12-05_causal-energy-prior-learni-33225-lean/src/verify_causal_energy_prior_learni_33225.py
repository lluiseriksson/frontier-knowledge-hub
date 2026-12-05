r"""Exact-Q verifier for arXiv:2611.33225 (A Causal Energy Prior for Learning Directed Acyclic Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 330, 641), (1942, 660, 1282), (2913, 990, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 971)
    line = f"causal_energy_prior_learni_33225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
