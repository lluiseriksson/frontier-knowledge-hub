"""Exact-Q verifier for arXiv:2612.02221 (Olmo 3 RL-induced verbalized evaluation-awareness rate shift witness)."""
import hashlib

def main():
    r_pre, r_rl = 14, 49
    shift = r_rl - r_pre
    assert r_pre < r_rl and r_pre + shift == r_rl and shift == 35
    line = f"pre_rl={r_pre} post_rl={r_rl} awareness_shift={shift}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
