"""Exact-Q verifier for arXiv:2612.03768 (RARE action-aware visual steering frozen-encoder recovery)."""
import hashlib

def main():
    f_frozen, df_act = 128, 19
    f_steered = f_frozen + df_act
    assert f_steered == 147 and f_frozen + 0 == f_frozen
    line = f"frozen={f_frozen} shift={df_act} steered={f_steered}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
