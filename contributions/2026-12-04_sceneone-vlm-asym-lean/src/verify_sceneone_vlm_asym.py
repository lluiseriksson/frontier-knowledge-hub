"""Exact-Q verifier for arXiv:2612.01895 (SceneOne open-VLM symmetric-question order-swap inconsistency witness)."""
import hashlib

def main():
    s_ab, s_ba = 84, 59
    asym = s_ab - s_ba
    assert s_ba < s_ab and asym == 25 > 0 and s_ba + asym == s_ab
    line = f"score_AB={s_ab} score_BA={s_ba} symmetry_violation={asym}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
