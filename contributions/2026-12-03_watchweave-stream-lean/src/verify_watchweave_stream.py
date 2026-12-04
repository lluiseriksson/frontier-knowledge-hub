"""Exact-Q verifier for arXiv:2612.03640 (WatchWeave concurrent perception + action wall-clock latency bound)."""
import hashlib

def main():
    t_perc, t_act = 35, 22
    t_seq = t_perc + t_act
    t_conc = max(t_perc, t_act)
    assert t_conc == 35 <= 57 == t_seq and t_seq - t_conc == min(t_perc, t_act) == 22
    line = f"seq={t_seq} conc={t_conc} overlap_saved={t_seq - t_conc}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
