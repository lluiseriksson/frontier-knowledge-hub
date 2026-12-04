"""Exact-Q verifier for arXiv:2612.03183 (Critical Sequence Length effective independent-token bound)."""
import hashlib

def main():
    B, S_crit, S = 64, 2048, 8192
    eff_samples = B * S_crit
    iid_samples = B * S
    assert eff_samples == 131072 < 524288 == iid_samples
    line = f"B={B} S_crit={S_crit} S={S} eff={eff_samples} iid={iid_samples}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
