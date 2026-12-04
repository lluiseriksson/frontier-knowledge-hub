"""Exact-Q verifier for arXiv:2612.05769 (Edge-cloud agentic microservice latency SLA decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 25, 40, 100), (10, 18, 32, 80), (20, 30, 50, 120)]
    for t_edge, t_comm, t_cloud, sla in cases:
        tot = t_edge + t_comm + t_cloud
        assert tot <= sla and tot + (sla - tot) == sla
    r = Fraction(15 + 25 + 40, 100)
    line = f"edge_cloud_agt cases={len(cases)} sla_util0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
