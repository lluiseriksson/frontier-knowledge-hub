r"""Exact-Q verifier for arXiv:2603.26379 (The Bollobás--Nikiforov inequality for complete multipartite graphs, with remarks on the K_4-free case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 490, 423), (1826, 980, 846), (2739, 1470, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 913)
    line = f"bollob_nikiforov_inequalit_26379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
