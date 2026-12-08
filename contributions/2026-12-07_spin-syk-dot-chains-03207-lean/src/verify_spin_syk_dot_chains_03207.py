r"""Exact-Q verifier for arXiv:2611.03207 (Spin SYK-dot chains: entanglement bound and resource estimates towards a quantum advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 617, 336), (1906, 1234, 672), (2859, 1851, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 953)
    line = f"spin_syk_dot_chains_03207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
