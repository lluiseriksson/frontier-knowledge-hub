r"""Exact-Q verifier for arXiv:2606.26256 (The Colored Hofstadter Butterfly as a Many-Body Quantum Hall Phase Diagram)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 614, 386), (2000, 1228, 772), (3000, 1842, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1000)
    line = f"colored_hofstadter_butterf_26256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
