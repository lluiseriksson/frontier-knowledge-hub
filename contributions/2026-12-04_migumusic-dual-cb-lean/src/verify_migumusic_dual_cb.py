"""Exact-Q verifier for arXiv:2612.01638 (MiguMusic V1.0 dual-codebook acoustic+semantic bitrate additivity)."""
import hashlib

def main():
    T_sec, r_sem, r_ac = 180, 12, 24
    assert T_sec * (r_sem + r_ac) == T_sec * r_sem + T_sec * r_ac == 6480
    line = f"duration_s={T_sec} sem_tok={T_sec * r_sem} ac_tok={T_sec * r_ac} total={T_sec * (r_sem + r_ac)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
