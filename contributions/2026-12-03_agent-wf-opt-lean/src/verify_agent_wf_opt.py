"""Exact-Q verifier for arXiv:2612.03811 (Agent Workflows parallel vs sequential stage latency savings)."""
import hashlib

def main():
    t1, t2 = 14, 29
    t_seq, t_par = t1 + t2, max(t1, t2)
    assert t_par == 29 <= 43 == t_seq and t_seq - t_par == min(t1, t2) == 14
    line = f"seq={t_seq} par={t_par} saved={t_seq - t_par}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
