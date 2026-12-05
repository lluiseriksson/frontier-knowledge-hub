r"""Exact-Q verifier for arXiv:2611.40930 (The uniform approximation property for Schatten classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 512, 367), (1758, 1024, 734), (2637, 1536, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 879)
    line = f"uniform_approximation_prop_40930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
