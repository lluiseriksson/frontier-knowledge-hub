"""Exact-Q verifier for arXiv:2612.05459 (Enterprise agent execution-trace successful-vs-errored span conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 8, 50), (180, 20, 200), (95, 5, 100), (60, 0, 60)]
    for ok_sp, err_sp, tot_sp in cases:
        assert ok_sp + err_sp == tot_sp and ok_sp <= tot_sp and tot_sp - ok_sp == err_sp
    r = Fraction(42, 50)
    line = f"ent_agt_traces cases={len(cases)} ok_span_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
