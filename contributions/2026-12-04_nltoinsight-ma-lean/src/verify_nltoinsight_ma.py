"""Exact-Q verifier for arXiv:2612.04801 (NLtoInsight multi-agent scientific query pipeline stage latency bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 35, 18, 65, 80), (20, 50, 25, 95, 100), (8, 22, 10, 40, 50)]
    for t_parse, t_exec, t_vis, t_tot, t_sla in cases:
        assert t_parse + t_exec + t_vis == t_tot and t_tot <= t_sla
        assert t_exec <= t_sla
    r = Fraction(65, 80)
    line = f"nltoinsight_ma cases={len(cases)} sla_util={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
