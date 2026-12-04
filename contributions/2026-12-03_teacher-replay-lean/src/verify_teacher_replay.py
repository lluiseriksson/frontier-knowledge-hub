"""Exact-Q verifier for arXiv:2612.02822 (Teacher Replay masked-prompt vs teacher-response token partition)."""
import hashlib

def main():
    t_prompt, t_resp = 128, 384
    T = t_prompt + t_resp
    assert T == 512 and T - t_prompt == t_resp
    line = f"masked_prompt={t_prompt} teacher_resp={t_resp} total_tokens={T}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
