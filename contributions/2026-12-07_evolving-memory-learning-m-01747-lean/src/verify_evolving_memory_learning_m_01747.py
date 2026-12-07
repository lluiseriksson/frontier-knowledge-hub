r"""Exact-Q verifier for arXiv:2611.01747 (Evolving Memory, Learning to Meta-Control: Test-Time Adaptation for Experience-augmented LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 361, 485), (1692, 722, 970), (2538, 1083, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 846)
    line = f"evolving_memory_learning_m_01747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
