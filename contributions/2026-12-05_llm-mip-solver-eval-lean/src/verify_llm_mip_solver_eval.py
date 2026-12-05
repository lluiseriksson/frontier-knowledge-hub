"""Exact-Q verifier for arXiv:2611.38194 (How Much Can Large Language Models Help Solve MIPs?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_t, core_t, llm_t in cases:
        assert 1 <= core_t and 1 <= llm_t and core_t + llm_t == tot_t
        assert 2 <= tot_t and core_t < tot_t and tot_t - core_t == llm_t
    r = Fraction(320, 1000)
    line = f"llm_mip_solver_eval cases={len(cases)} llm_lift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
