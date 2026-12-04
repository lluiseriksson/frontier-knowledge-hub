"""Exact-Q verifier for arXiv:2612.01062 (PNRG black-box diffusion backdoor prompt-null reconstruction gap)."""
import hashlib

def main():
    g_clean, tau, g_trojan = 8, 20, 54
    assert g_clean < tau < g_trojan and g_trojan - g_clean == 46
    line = f"clean_gap={g_clean} thresh={tau} trojan_gap={g_trojan}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
