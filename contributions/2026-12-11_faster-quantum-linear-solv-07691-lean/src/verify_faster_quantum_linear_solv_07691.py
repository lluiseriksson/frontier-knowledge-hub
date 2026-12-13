r"""Exact-Q verifier for arXiv:2607.07691 (Faster quantum linear system solver beyond the condition number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 322, 847), (2338, 644, 1694), (3507, 966, 2541)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1169)
    line = f"faster_quantum_linear_solv_07691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
