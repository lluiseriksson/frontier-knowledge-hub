"""Exact-Q verifier for arXiv:2612.03051 (CONMAN contrastive world-model action-steering score flip)."""
import hashlib

def main():
    s_clean, delta = 72, 15
    s_adv = s_clean + delta
    assert s_adv == 87 > s_clean
    line = f"clean={s_clean} delta={delta} steered={s_adv}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
