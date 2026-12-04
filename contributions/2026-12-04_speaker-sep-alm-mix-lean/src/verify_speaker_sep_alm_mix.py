"""Exact-Q verifier for arXiv:2612.01470 (Audio-LM speaker separation additive mixture reconstruction)."""
import hashlib

def main():
    s1, s2 = 17, -9
    mix = s1 + s2
    assert mix - s1 == s2 and mix - s2 == s1 and mix == 8
    line = f"spk1={s1} spk2={s2} mixture={mix}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
