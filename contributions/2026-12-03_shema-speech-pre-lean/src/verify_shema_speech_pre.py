"""Exact-Q verifier for arXiv:2612.03229 (SHEMA temporal-depth prefix parameter budget for frozen SpeechLLMs)."""
import hashlib

def main():
    layers, pref_len, dim = 24, 16, 128
    pref_params = layers * pref_len * dim
    assert pref_params == 49152
    line = f"layers={layers} pref_len={pref_len} dim={dim} prefix_params={pref_params}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
